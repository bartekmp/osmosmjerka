# isort: skip_file
import sys
from unittest.mock import AsyncMock, Mock, patch

import pytest

import starlette.staticfiles

import osmosmjerka.app as app_module
from osmosmjerka.app import app, ensure_demo_account
from fastapi.testclient import TestClient


# Patch StaticFiles before importing app
class DummyStaticFiles:
    def __init__(self, *args, **kwargs):
        pass

    def __call__(self, scope):
        pass


starlette.staticfiles.StaticFiles = DummyStaticFiles
sys.modules.pop("osmosmjerka.app", None)


@pytest.fixture
def client():
    return TestClient(app)


def test_main_app_structure():
    """Test that the main app imports correctly and includes the expected routers"""
    from osmosmjerka.app import app

    # Check that the app object exists and is a FastAPI instance
    assert app is not None
    assert hasattr(app, "routes")

    # Check that we have routes registered (from the routers)
    assert len(app.routes) > 0


def test_game_api_module_exists():
    """Test that the game_api module can be imported"""
    from osmosmjerka.game_api import router, get_grid_size_and_num_phrases

    assert router is not None
    assert hasattr(router, "prefix")
    assert router.prefix == "/api"
    assert callable(get_grid_size_and_num_phrases)


def test_admin_api_module_exists():
    """Test that the admin_api module can be imported"""
    from osmosmjerka.admin_api import router

    assert router is not None
    assert hasattr(router, "prefix")
    assert router.prefix == "/admin"


def test_get_grid_size_and_num_phrases_function():
    """Test the helper function works correctly"""
    from osmosmjerka.game_api import get_grid_size_and_num_phrases

    # Test easy difficulty
    size, num_phrases = get_grid_size_and_num_phrases([{"phrase": "a"}] * 10, "easy")
    assert size == 10 and num_phrases == 7

    # Test medium difficulty (new)
    size, num_phrases = get_grid_size_and_num_phrases([{"phrase": "a"}] * 10, "medium")
    assert size == 13 and num_phrases == 10

    # Test hard difficulty (previously medium)
    size, num_phrases = get_grid_size_and_num_phrases([{"phrase": "a"}] * 15, "hard")
    assert size == 15 and num_phrases == 12

    # Test very_hard difficulty (previously hard)
    size, num_phrases = get_grid_size_and_num_phrases([{"phrase": "a"}] * 20, "very_hard")
    assert size == 20 and num_phrases == 16

    # Test unknown difficulty defaults to easy
    size, num_phrases = get_grid_size_and_num_phrases([{"phrase": "a"}] * 10, "unknown")
    assert size == 10 and num_phrases == 7


@pytest.mark.asyncio
async def test_ensure_demo_account_noop_when_unconfigured(monkeypatch):
    """Prod (and any env that just doesn't set these two vars) must never get a demo account."""
    monkeypatch.setattr(app_module, "DEMO_USERNAME", "")
    monkeypatch.setattr(app_module, "DEMO_PASSWORD_HASH", "")
    mock_db = AsyncMock()
    monkeypatch.setattr(app_module, "db_manager", mock_db)

    await ensure_demo_account()()

    mock_db.get_account_by_username.assert_not_called()
    mock_db.create_account.assert_not_called()


@pytest.mark.asyncio
async def test_ensure_demo_account_creates_when_missing(monkeypatch):
    monkeypatch.setattr(app_module, "DEMO_USERNAME", "demo")
    monkeypatch.setattr(app_module, "DEMO_PASSWORD_HASH", "hashed-demo-pw")
    mock_db = AsyncMock()
    mock_db.get_account_by_username.return_value = None
    monkeypatch.setattr(app_module, "db_manager", mock_db)

    await ensure_demo_account()()

    mock_db.create_account.assert_called_once_with(
        username="demo",
        password_hash="hashed-demo-pw",
        role="regular",
        self_description="Demo account",
    )
    mock_db.update_account.assert_not_called()


@pytest.mark.asyncio
async def test_ensure_demo_account_refreshes_stale_password_hash(monkeypatch):
    monkeypatch.setattr(app_module, "DEMO_USERNAME", "demo")
    monkeypatch.setattr(app_module, "DEMO_PASSWORD_HASH", "new-hash")
    mock_db = AsyncMock()
    mock_db.get_account_by_username.return_value = {"id": 7, "password_hash": "old-hash"}
    monkeypatch.setattr(app_module, "db_manager", mock_db)

    await ensure_demo_account()()

    mock_db.create_account.assert_not_called()
    mock_db.update_account.assert_called_once_with(7, password_hash="new-hash")


@pytest.mark.asyncio
async def test_ensure_demo_account_leaves_matching_account_untouched(monkeypatch):
    monkeypatch.setattr(app_module, "DEMO_USERNAME", "demo")
    monkeypatch.setattr(app_module, "DEMO_PASSWORD_HASH", "same-hash")
    mock_db = AsyncMock()
    mock_db.get_account_by_username.return_value = {"id": 7, "password_hash": "same-hash"}
    monkeypatch.setattr(app_module, "db_manager", mock_db)

    await ensure_demo_account()()

    mock_db.create_account.assert_not_called()
    mock_db.update_account.assert_not_called()


class TestServerErrorSanitising:
    """21 handlers answer with ``detail=str(e)``. The sanitize_errors middleware only
    catches *unhandled* exceptions, so those raised HTTPExceptions sailed past it and
    returned internal text — database messages among them — to the client regardless of
    DEVELOPMENT_MODE.
    """

    def _app_with_failing_route(self, monkeypatch, development_mode):
        from fastapi import FastAPI, HTTPException

        monkeypatch.setattr(app_module, "DEVELOPMENT_MODE", development_mode)

        probe = FastAPI()
        for handler_type, handler in app.exception_handlers.items():
            probe.add_exception_handler(handler_type, handler)

        @probe.get("/boom")
        async def boom():
            raise HTTPException(status_code=500, detail='relation "accounts" does not exist')

        @probe.get("/not-found")
        async def not_found():
            raise HTTPException(status_code=404, detail="Phrase set not found")

        return TestClient(probe, raise_server_exceptions=False)

    def test_a_500_detail_is_replaced_in_production(self, monkeypatch):
        response = self._app_with_failing_route(monkeypatch, development_mode=False).get("/boom")

        assert response.status_code == 500
        assert "accounts" not in response.text

    def test_a_500_detail_is_kept_in_development(self, monkeypatch):
        response = self._app_with_failing_route(monkeypatch, development_mode=True).get("/boom")

        assert response.status_code == 500
        assert "accounts" in response.text

    def test_client_error_details_are_untouched(self, monkeypatch):
        """4xx details are written for the user and carry no internal state."""
        response = self._app_with_failing_route(monkeypatch, development_mode=False).get("/not-found")

        assert response.status_code == 404
        assert response.json()["detail"] == "Phrase set not found"


class TestStartupWithAnUnreachableDatabase:
    """A database outage must delay readiness, not kill the pod.

    The liveness probe only checks that the port is open, so blocking startup until the
    database answers gets the container restarted instead of letting it wait and recover.
    """

    @pytest.mark.asyncio
    async def test_connecting_is_retried_until_the_database_answers(self):
        connect = AsyncMock(side_effect=[OSError("unreachable"), OSError("unreachable"), None])
        sleep = AsyncMock()

        with (
            patch.object(app_module.db_manager, "connect", connect),
            patch.object(app_module.asyncio, "sleep", sleep),
        ):
            await app_module._retry_forever(app_module.db_manager.connect, "Database connection")

        assert connect.await_count == 3
        delays = [call.args[0] for call in sleep.await_args_list]
        assert delays == [1, 2], "the delay has to back off between attempts"

    @pytest.mark.asyncio
    async def test_the_backoff_is_capped(self):
        failures = [OSError("unreachable")] * 12
        connect = AsyncMock(side_effect=[*failures, None])
        sleep = AsyncMock()

        with (
            patch.object(app_module.db_manager, "connect", connect),
            patch.object(app_module.asyncio, "sleep", sleep),
        ):
            await app_module._retry_forever(app_module.db_manager.connect, "Database connection")

        delays = [call.args[0] for call in sleep.await_args_list]
        assert max(delays) == app_module.DB_RETRY_MAX_DELAY_SECONDS

    @pytest.mark.asyncio
    async def test_startup_completes_while_the_database_is_down(self):
        """The old behaviour raised here, which is what put the pod in CrashLoopBackOff."""
        with (
            patch.object(app_module, "SECRET_KEY", "test-key"),
            patch.object(app_module.db_manager, "connect", AsyncMock(side_effect=OSError("unreachable"))),
            patch.object(app_module.db_manager, "disconnect", AsyncMock()),
            patch.object(app_module.asyncio, "sleep", AsyncMock()),
        ):
            started = False
            async with app_module.lifespan(app_module.app):
                started = True

        assert started, "startup must yield so uvicorn begins serving"

    @pytest.mark.asyncio
    async def test_the_accounts_are_bootstrapped_once_the_database_answers(self):
        ensure_root = AsyncMock()
        ensure_demo = AsyncMock()

        with (
            patch.object(app_module.db_manager, "connect", AsyncMock()),
            patch.object(app_module, "ensure_root_admin_account", Mock(return_value=ensure_root)),
            patch.object(app_module, "ensure_demo_account", Mock(return_value=ensure_demo)),
            patch.object(app_module, "start_maintenance", Mock(return_value=None)),
        ):
            assert await app_module._connect_and_bootstrap() is None

        ensure_root.assert_awaited_once()
        ensure_demo.assert_awaited_once()

    @pytest.mark.asyncio
    async def test_a_failed_root_admin_bootstrap_is_retried_not_skipped(self):
        """Carrying on would serve the previous password after a credential rotation."""
        ensure_root = AsyncMock(side_effect=[OSError("transient"), None])
        ensure_demo = AsyncMock()

        with (
            patch.object(app_module.db_manager, "connect", AsyncMock()),
            patch.object(app_module, "ensure_root_admin_account", Mock(return_value=ensure_root)),
            patch.object(app_module, "ensure_demo_account", Mock(return_value=ensure_demo)),
            patch.object(app_module, "start_maintenance", Mock(return_value=None)),
            patch.object(app_module.asyncio, "sleep", AsyncMock()),
        ):
            await app_module._connect_and_bootstrap()

        assert ensure_root.await_count == 2
        ensure_demo.assert_awaited_once()
