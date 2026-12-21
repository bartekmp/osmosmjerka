from datetime import UTC, datetime, timedelta
from unittest.mock import MagicMock

import pytest
from fastapi import HTTPException, Request
from jose import jwt


class DummyRequest(MagicMock):
    def __init__(self, token):
        super().__init__(spec=Request)
        self.headers = {"Authorization": token}


def test_create_access_token_and_verify(monkeypatch):
    # Patch env vars and reload module-level vars
    monkeypatch.setenv("ADMIN_SECRET_KEY", "testsecret")
    monkeypatch.setenv("ADMIN_USERNAME", "admin")
    monkeypatch.setenv("ADMIN_PASSWORD_HASH", "hash")
    # Reload module-level vars
    import importlib

    import osmosmjerka.auth as auth_mod

    importlib.reload(auth_mod)

    data = {"sub": "admin"}
    token = auth_mod.create_access_token(data)
    assert isinstance(token, str)
    # Should verify and return user dict
    assert auth_mod.verify_token(token) == {"id": 0, "role": "root_admin", "username": "admin"}


def test_create_access_token_missing_secret(monkeypatch):
    import osmosmjerka.auth as auth_mod

    monkeypatch.setattr(auth_mod, "SECRET_KEY", "")
    with pytest.raises(HTTPException) as exc:
        auth_mod.create_access_token({"sub": "admin"})
    assert exc.value.status_code == 500


def test_verify_token_invalid_token(monkeypatch):
    monkeypatch.setenv("ADMIN_SECRET_KEY", "testsecret")
    monkeypatch.setenv("ADMIN_USERNAME", "admin")
    import importlib

    import osmosmjerka.auth as auth_mod

    importlib.reload(auth_mod)
    with pytest.raises(HTTPException) as exc:
        auth_mod.verify_token("not.a.jwt")
    assert exc.value.status_code == 401


def test_verify_token_wrong_user(monkeypatch):
    monkeypatch.setenv("ADMIN_SECRET_KEY", "testsecret")
    monkeypatch.setenv("ADMIN_USERNAME", "admin")
    import importlib

    import osmosmjerka.auth as auth_mod

    importlib.reload(auth_mod)
    # Create token with wrong username and explicit role/user_id
    token = jwt.encode(
        {"sub": "notadmin", "role": "user", "user_id": 123, "exp": datetime.now(UTC) + timedelta(minutes=5)},
        "testsecret",
        algorithm="HS256",
    )
    # Should return user dict for any username
    assert auth_mod.verify_token(token) == {"id": 123, "role": "user", "username": "notadmin"}


@pytest.mark.asyncio
async def test_get_current_user_success(monkeypatch):
    monkeypatch.setenv("ADMIN_SECRET_KEY", "testsecret")
    monkeypatch.setenv("ADMIN_USERNAME", "admin")
    import importlib

    import osmosmjerka.auth as auth_mod

    importlib.reload(auth_mod)
    token = auth_mod.create_access_token({"sub": "admin"})
    req = DummyRequest(f"Bearer {token}")
    result = await auth_mod.get_current_user(req)
    assert result == {"id": 0, "role": "root_admin", "username": "admin"}


@pytest.mark.asyncio
async def test_get_current_user_missing_header(monkeypatch):
    monkeypatch.setenv("ADMIN_SECRET_KEY", "testsecret")
    monkeypatch.setenv("ADMIN_USERNAME", "admin")
    import importlib

    import osmosmjerka.auth as auth_mod

    importlib.reload(auth_mod)
    req = DummyRequest("")
    with pytest.raises(HTTPException) as exc:
        await auth_mod.get_current_user(req)
    assert exc.value.status_code == 401


@pytest.mark.asyncio
async def test_get_current_user_invalid_prefix(monkeypatch):
    monkeypatch.setenv("ADMIN_SECRET_KEY", "testsecret")
    monkeypatch.setenv("ADMIN_USERNAME", "admin")
    import importlib

    import osmosmjerka.auth as auth_mod

    importlib.reload(auth_mod)
    token = auth_mod.create_access_token({"sub": "admin"})
    req = DummyRequest(f"Token {token}")
    with pytest.raises(HTTPException) as exc:
        await auth_mod.get_current_user(req)
    assert exc.value.status_code == 401


@pytest.mark.asyncio
async def test_the_root_admin_cannot_log_in_with_a_stale_database_hash(monkeypatch):
    """The DB row is reconciled from ADMIN_PASSWORD_HASH at startup.

    Falling through to it would let the previous password work until that has run,
    which defeats a credential rotation.
    """
    import importlib
    from unittest.mock import AsyncMock, patch

    import bcrypt
    import osmosmjerka.auth as auth_mod

    current = bcrypt.hashpw(b"new-password", bcrypt.gensalt()).decode()
    stale = bcrypt.hashpw(b"old-password", bcrypt.gensalt()).decode()

    monkeypatch.setenv("ADMIN_SECRET_KEY", "testsecret")
    monkeypatch.setenv("ADMIN_USERNAME", "admin")
    monkeypatch.setenv("ADMIN_PASSWORD_HASH", current)
    importlib.reload(auth_mod)

    stale_row = AsyncMock(
        return_value={"id": 0, "username": "admin", "role": "root_admin", "is_active": True, "password_hash": stale}
    )
    with (
        patch.object(auth_mod.db_manager, "get_account_by_username", stale_row),
        patch.object(auth_mod.db_manager, "update_last_login", AsyncMock()),
    ):
        assert await auth_mod.authenticate_user("admin", "old-password") is None
        assert await auth_mod.authenticate_user("admin", "new-password") == {
            "username": "admin",
            "role": "root_admin",
            "id": 0,
        }
