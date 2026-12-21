import asyncio
import os
import sys
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request, Response
from fastapi.exception_handlers import http_exception_handler
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, JSONResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from starlette.exceptions import HTTPException as StarletteHTTPException

# isort: off
from osmosmjerka.logging_config import get_logger

# isort: on
from osmosmjerka.admin_api import router as admin_router
from osmosmjerka.auth import ROOT_ADMIN_PASSWORD_HASH, ROOT_ADMIN_USERNAME, SECRET_KEY
from osmosmjerka.database import db_manager
from osmosmjerka.game_api import router as game_router
from osmosmjerka.maintenance import start_maintenance, stop_maintenance

# Get logger for this module
logger = get_logger(__name__)

# List of API endpoints that should be ignored for the SPA routing
API_ENDPOINTS = ["api/", "admin/"]

# Static file extensions that should not be handled by SPA routing
STATIC_FILE_EXTENSIONS = [
    ".ico",
    ".png",
    ".jpg",
    ".jpeg",
    ".gif",
    ".svg",
    ".webp",
    ".css",
    ".js",
    ".json",
    ".txt",
    ".xml",
    ".pdf",
    ".woff",
    ".woff2",
    ".ttf",
    ".eot",
    ".otf",
]

# Check if we're in development mode
DEVELOPMENT_MODE = os.getenv("DEVELOPMENT_MODE", "false").lower() == "true"
FRONTEND_DEV_URL = "http://localhost:3210"

# Optional demo account, meant for the staging environment only. Unset in prod (and by
# default everywhere), so this is a no-op there. See ensure_demo_account() below.
DEMO_USERNAME = os.getenv("DEMO_USERNAME", "")
DEMO_PASSWORD_HASH = os.getenv("DEMO_PASSWORD_HASH", "")

# Request size limits (in bytes)
MAX_REQUEST_SIZE = int(os.getenv("MAX_REQUEST_SIZE", str(2 * 1024 * 1024)))  # 2MB default

# CORS configuration - restrict to actual domains
ALLOWED_ORIGINS = [
    "https://osmosmjerka.app",
    "https://osmosmjerka.lel.lu",  # staging
    FRONTEND_DEV_URL,  # localhost development server
]

# Content Security Policy. Every allowance below is something the app actually needs:
#   'wasm-unsafe-eval' + blob: worker  - Piper TTS (ONNX Runtime and the espeak-ng
#                                        phonemizer are both WASM, run in a worker)
#   huggingface.co                     - where piper-tts-web fetches voice models from
#   style-src 'unsafe-inline'          - MUI/emotion injects styles at runtime
#   fonts.googleapis.com/gstatic.com   - the webfonts linked from index.html
#   blob: in media/img                 - audio playback and file downloads built from Blobs
# Reported-but-not-enforced would be safer to roll out, but the app already runs without a
# CSP, so anything it breaks is visible immediately in staging rather than in the wild.
_CSP_DIRECTIVES = [
    "default-src 'self'",
    "script-src 'self' 'wasm-unsafe-eval'",
    "worker-src 'self' blob:",
    "style-src 'self' 'unsafe-inline' https://fonts.googleapis.com",
    "font-src 'self' data: https://fonts.gstatic.com",
    "img-src 'self' data: blob:",
    "media-src 'self' blob:",
    "connect-src 'self' https://huggingface.co https://cdn-lfs.huggingface.co",
    "object-src 'none'",
    "base-uri 'self'",
    "form-action 'self'",
    "frame-ancestors 'none'",
]
CONTENT_SECURITY_POLICY = "; ".join(_CSP_DIRECTIVES)


# Initialize the FastAPI application
def ensure_root_admin_account():
    async def _ensure():
        if not (ROOT_ADMIN_USERNAME and ROOT_ADMIN_PASSWORD_HASH):
            return

        by_username = await db_manager.get_account_by_username(ROOT_ADMIN_USERNAME)
        by_id = await db_manager.get_account_by_id(0)

        # If there is a conflict, log error and exit
        if by_id and by_id.get("username") != ROOT_ADMIN_USERNAME:
            logger.error(
                "Fatal: Account with id=0 exists but has wrong username. Please resolve manually.",
                extra={
                    "found_username": by_id.get("username"),
                    "expected_username": ROOT_ADMIN_USERNAME,
                    "account_id": 0,
                },
            )
            sys.exit(1)
        if by_username and by_username.get("id") != 0:
            logger.error(
                "Fatal: Account with correct username exists but has wrong id. Please resolve manually.",
                extra={
                    "username": ROOT_ADMIN_USERNAME,
                    "found_id": by_username.get("id"),
                    "expected_id": 0,
                },
            )
            sys.exit(1)

        # If neither exists, create the correct one
        if not by_id and not by_username:
            await db_manager.create_account(
                username=ROOT_ADMIN_USERNAME,
                password_hash=ROOT_ADMIN_PASSWORD_HASH,
                role="root_admin",
                self_description="Root admin account",
                id=0,
            )
            return

        # If the correct one exists, update fields as needed.
        # Note: get_account_by_id omits password_hash (to avoid leaking it via the
        # user-management API), so read the stored hash from by_username, whose query
        # selects all columns. Otherwise the comparison always sees None and warns +
        # rewrites the hash on every startup.
        account = by_id or by_username
        if account:
            updates = {}
            existing_hash = (by_username or {}).get("password_hash")
            if existing_hash != ROOT_ADMIN_PASSWORD_HASH:
                logger.warning(
                    "Root admin password hash in DB differs from ADMIN_PASSWORD_HASH env var. Updating password hash.",
                    extra={"username": ROOT_ADMIN_USERNAME},
                )
                updates["password_hash"] = ROOT_ADMIN_PASSWORD_HASH
            if updates:
                await db_manager.update_account(0, **updates)

    return _ensure


def ensure_demo_account():
    """Create/refresh an optional demo account from DEMO_USERNAME/DEMO_PASSWORD_HASH.

    Meant for the staging environment, whose DB is periodically overwritten with a
    fresh clone of prod's (see the GitOps deploy pipeline) — running this on every
    startup makes the demo account self-healing across those clones instead of a
    one-off manual insert that the next deploy would silently wipe out. Prod (and any
    environment that simply doesn't set these two env vars) never gets a demo account,
    so this never puts one in front of real users.
    """

    async def _ensure():
        if not (DEMO_USERNAME and DEMO_PASSWORD_HASH):
            return

        existing = await db_manager.get_account_by_username(DEMO_USERNAME)
        if not existing:
            await db_manager.create_account(
                username=DEMO_USERNAME,
                password_hash=DEMO_PASSWORD_HASH,
                role="regular",
                self_description="Demo account",
            )
            return

        if existing.get("password_hash") != DEMO_PASSWORD_HASH:
            await db_manager.update_account(existing["id"], password_hash=DEMO_PASSWORD_HASH)

    return _ensure


DB_RETRY_FIRST_DELAY_SECONDS = 1
DB_RETRY_MAX_DELAY_SECONDS = 30


async def _retry_forever(step, description: str):
    """Retry until the step succeeds, so a failure delays readiness instead of being skipped."""
    delay = DB_RETRY_FIRST_DELAY_SECONDS
    while True:
        try:
            return await step()
        except asyncio.CancelledError:
            raise
        except Exception as e:
            logger.warning(
                "%s failed, retrying",
                description,
                extra={"error": str(e), "retry_in_seconds": delay},
            )
            await asyncio.sleep(delay)
            delay = min(delay * 2, DB_RETRY_MAX_DELAY_SECONDS)


async def _connect_and_bootstrap() -> asyncio.Task | None:
    """Connect and verify the built-in accounts, then start the maintenance sweep."""
    await _retry_forever(db_manager.connect, "Database connection")
    logger.info("Database connection established")

    # Retried rather than skipped: serving with a stale root admin password would
    # silently defeat a credential rotation.
    await _retry_forever(ensure_root_admin_account(), "Root admin bootstrap")
    logger.info("Root admin account verified")

    await _retry_forever(ensure_demo_account(), "Demo account bootstrap")
    if DEMO_USERNAME and DEMO_PASSWORD_HASH:
        logger.info("Demo account verified")
    else:
        logger.info("Demo account not configured (skipped)")

    logger.info("Application ready to accept requests")
    return start_maintenance()


@asynccontextmanager
async def lifespan(_: FastAPI):
    logger.info("Application startup initiated")

    # Fail fast and loudly: without this, a missing key only surfaces at the first
    # login attempt (create_access_token), and jwt.decode silently fails with "" for
    # every request until then.
    if not SECRET_KEY:
        raise RuntimeError("ADMIN_SECRET_KEY is not set - refusing to start")

    # Startup must not block on the database. The liveness probe only checks that the
    # port is open, so waiting here gets the container restarted instead of recovering.
    bootstrap = asyncio.create_task(_connect_and_bootstrap())

    yield

    logger.info("Application shutdown initiated")
    bootstrap.cancel()
    maintenance_task = None
    try:
        maintenance_task = await bootstrap
    except asyncio.CancelledError:
        pass
    await stop_maintenance(maintenance_task)
    await db_manager.disconnect()
    logger.info("Application shutdown complete")


app = FastAPI(lifespan=lifespan)


# Request size limit middleware
@app.middleware("http")
async def check_request_size(request: Request, call_next):
    """Check and reject requests that exceed size limits."""
    content_length = request.headers.get("content-length")
    if content_length:
        try:
            size = int(content_length)
            if size > MAX_REQUEST_SIZE:
                logger.warning(
                    "Request size limit exceeded",
                    extra={
                        "size": size,
                        "max_size": MAX_REQUEST_SIZE,
                        "path": request.url.path,
                        "client_ip": request.client.host if request.client else None,
                    },
                )
                return JSONResponse(
                    {"error": "Request too large."},
                    status_code=413,
                )
        except ValueError:
            # Invalid content-length header, let it through (will fail later if needed)
            pass
    return await call_next(request)


# Error sanitization middleware
@app.middleware("http")
async def sanitize_errors(request: Request, call_next):
    """Sanitize error messages in production to prevent information leakage."""
    try:
        response = await call_next(request)
        return response
    except Exception as exc:
        # Log the full error for debugging
        logger.exception("Unhandled exception in request", extra={"path": request.url.path})

        # In production, return generic error message
        if not DEVELOPMENT_MODE:
            return JSONResponse(
                {"error": "An internal error occurred. Please try again later."},
                status_code=500,
            )
        # In development, return the actual error for debugging
        return JSONResponse(
            {"error": str(exc), "type": type(exc).__name__},
            status_code=500,
        )


@app.exception_handler(StarletteHTTPException)
async def sanitize_server_error_details(request: Request, exc: StarletteHTTPException) -> Response:
    """Keep internal error text out of 5xx responses.

    Handlers across the app answer with ``HTTPException(500, detail=str(e))``. That is a
    *handled* exception, so the sanitize_errors middleware above never sees it and the
    original text - database messages included - reached the client whatever
    DEVELOPMENT_MODE said. Sanitising here covers every such handler at once, including
    ones added later. 4xx details are written for the user and are left alone.
    """
    if exc.status_code >= 500 and not DEVELOPMENT_MODE:
        logger.error(
            "Server error returned to client",
            extra={"path": request.url.path, "status_code": exc.status_code, "detail": str(exc.detail)},
        )
        exc = StarletteHTTPException(
            status_code=exc.status_code,
            detail="An internal error occurred. Please try again later.",
            headers=exc.headers,
        )
    return await http_exception_handler(request, exc)


# Add security headers middleware
@app.middleware("http")
async def add_security_headers(request: Request, call_next):
    """Add security headers to all responses."""
    response = await call_next(request)
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    # Don't leak the full URL (share links carry a capability token in the path) to
    # third-party hosts.
    response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
    # Nothing here uses the camera, microphone or geolocation; deny them outright.
    response.headers["Permissions-Policy"] = "camera=(), microphone=(), geolocation=(), payment=()"
    response.headers["Content-Security-Policy"] = CONTENT_SECURITY_POLICY
    # Only add HSTS in production (HTTPS)
    if not DEVELOPMENT_MODE:
        response.headers["Strict-Transport-Security"] = "max-age=31536000; includeSubDomains"
    return response


# Enable CORS with restricted origins
app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
    allow_headers=["Content-Type", "Authorization"],
)

# Include API routers
app.include_router(game_router)
app.include_router(admin_router)

# Serve static files at /static (only if not in development mode and directory exists)
if not DEVELOPMENT_MODE and os.path.isdir("static"):
    app.mount("/static", StaticFiles(directory="static", html=True), name="static")


# Serve the SPA for all non-API routes
@app.get("/{path:path}")
async def serve_spa(request: Request, path: str):
    """Serve the Single Page Application for all non-API routes."""
    # Check if the request is for an API endpoint
    if any(path.startswith(endpoint) for endpoint in API_ENDPOINTS):
        # This shouldn't happen if routing is correct, but just in case
        return JSONResponse({"error": "Not found"}, status_code=404)

    # Check if the request is for a static file (should be handled by StaticFiles mount)
    if any(path.endswith(ext) for ext in STATIC_FILE_EXTENSIONS):
        # In production, these should be served from /static/ path
        # If someone is requesting them from root, return 404
        return JSONResponse({"error": "Not found"}, status_code=404)

    # In development mode, redirect to frontend dev server
    if DEVELOPMENT_MODE:
        redirect_url = f"{FRONTEND_DEV_URL}/{path}" if path else FRONTEND_DEV_URL
        return RedirectResponse(url=redirect_url, status_code=302)

    # Serve the SPA
    return FileResponse("static/index.html")
