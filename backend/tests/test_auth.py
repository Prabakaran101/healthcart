"""
Auth service unit tests — run with: pytest tests/ -v
"""
import pytest
from unittest.mock import MagicMock, patch
from fastapi import HTTPException

# ── patch DB before importing services ──
import sys, types
mock_db_module = types.ModuleType("app.database")
mock_db_module.get_db = lambda: None
sys.modules.setdefault("app.database", mock_db_module)

import os
os.environ.setdefault("SECRET_KEY", "test_secret_key_that_is_long_enough_32")

from app.services.auth_service import (
    hash_password, verify_password,
    create_access_token, create_refresh_token, decode_token,
)


def test_password_hash_and_verify():
    hashed = hash_password("MyPass@123")
    assert verify_password("MyPass@123", hashed) is True
    assert verify_password("WrongPass", hashed)  is False


def test_access_token_contains_sub():
    token   = create_access_token({"sub": "42", "role": "customer"})
    payload = decode_token(token)
    assert payload["sub"]  == "42"
    assert payload["type"] == "access"


def test_refresh_token_type():
    token   = create_refresh_token(7)
    payload = decode_token(token)
    assert payload["sub"]  == "7"
    assert payload["type"] == "refresh"


def test_decode_invalid_token_raises():
    with pytest.raises(HTTPException) as exc:
        decode_token("not.a.valid.jwt")
    assert exc.value.status_code == 401


def test_register_duplicate_email_raises():
    from app.services.auth_service import register_user
    db = MagicMock()
    db.query.return_value.filter.return_value.first.return_value = MagicMock()  # user exists
    with pytest.raises(HTTPException) as exc:
        register_user(db, "Test", "dup@test.com", "Pass@123")
    assert exc.value.status_code == 409


def test_authenticate_wrong_password_raises():
    from app.services.auth_service import authenticate_user
    db = MagicMock()
    fake_user = MagicMock()
    fake_user.is_active     = True
    fake_user.password_hash = hash_password("correct_pass")
    db.query.return_value.filter.return_value.first.return_value = fake_user
    with pytest.raises(HTTPException) as exc:
        authenticate_user(db, "x@x.com", "wrong_pass")
    assert exc.value.status_code == 401
