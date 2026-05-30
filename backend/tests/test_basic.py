"""
Basic backend tests — run with: pytest tests/ -v
"""
import pytest
from fastapi.testclient import TestClient
from unittest.mock import patch, MagicMock
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))


# ── Auth service unit tests ───────────────────────────────────────
def test_hash_and_verify_password():
    from app.services.auth_service import hash_password, verify_password
    hashed = hash_password("TestPass@123")
    assert verify_password("TestPass@123", hashed)
    assert not verify_password("WrongPass", hashed)


def test_create_access_token_contains_sub():
    from app.services.auth_service import create_access_token, decode_token
    token = create_access_token({"sub": "42", "role": "customer"})
    payload = decode_token(token)
    assert payload["sub"] == "42"
    assert payload["role"] == "customer"
    assert payload["type"] == "access"


def test_create_refresh_token():
    from app.services.auth_service import create_refresh_token, decode_token
    token = decode_token(create_refresh_token(7))
    assert token["sub"] == "7"
    assert token["type"] == "refresh"


def test_decode_invalid_token_raises():
    from app.services.auth_service import decode_token
    from fastapi import HTTPException
    with pytest.raises(HTTPException) as exc:
        decode_token("not.a.valid.token")
    assert exc.value.status_code == 401


# ── Product service unit tests ────────────────────────────────────
def test_slugify_basic():
    from app.services.product_service import slugify
    assert slugify("Vitamin C 1000mg Tablets") == "vitamin-c-1000mg-tablets"


def test_slugify_special_chars():
    from app.services.product_service import slugify
    assert slugify("Omega-3 Fish Oil (1000mg)!") == "omega-3-fish-oil-1000mg"


# ── Cart service unit tests ───────────────────────────────────────
def test_delivery_charge_applied_below_threshold():
    from app.services.cart_service import DELIVERY_FREE_ABOVE, DELIVERY_CHARGE
    from decimal import Decimal
    subtotal = Decimal("300")
    expected_delivery = DELIVERY_CHARGE if subtotal < DELIVERY_FREE_ABOVE else Decimal("0")
    assert expected_delivery == DELIVERY_CHARGE


def test_no_delivery_charge_above_threshold():
    from app.services.cart_service import DELIVERY_FREE_ABOVE, DELIVERY_CHARGE
    from decimal import Decimal
    subtotal = Decimal("600")
    expected_delivery = DELIVERY_CHARGE if subtotal < DELIVERY_FREE_ABOVE else Decimal("0")
    assert expected_delivery == Decimal("0")


# ── Order EMI / calculation test ──────────────────────────────────
def test_order_total_includes_delivery():
    from decimal import Decimal
    from app.services.cart_service import DELIVERY_FREE_ABOVE, DELIVERY_CHARGE
    subtotal  = Decimal("200")
    delivery  = Decimal("0") if subtotal >= DELIVERY_FREE_ABOVE else DELIVERY_CHARGE
    total     = subtotal + delivery
    assert total == Decimal("249")  # 200 + 49


def test_order_total_free_delivery():
    from decimal import Decimal
    from app.services.cart_service import DELIVERY_FREE_ABOVE, DELIVERY_CHARGE
    subtotal = Decimal("600")
    delivery = Decimal("0") if subtotal >= DELIVERY_FREE_ABOVE else DELIVERY_CHARGE
    assert delivery == Decimal("0")
    assert subtotal + delivery == Decimal("600")
