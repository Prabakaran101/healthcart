"""
Cart service unit tests
"""
import pytest
from unittest.mock import MagicMock, patch
from decimal import Decimal
from fastapi import HTTPException
from app.services.cart_service import (
    DELIVERY_FREE_ABOVE, DELIVERY_CHARGE, get_cart, add_to_cart
)


def _make_product(id=1, price="199.00", stock=50, active=True):
    p = MagicMock()
    p.id       = id
    p.price    = Decimal(price)
    p.stock    = stock
    p.is_active = active
    return p


def test_free_delivery_when_above_threshold():
    """Cart total >= 499 → delivery = 0"""
    db   = MagicMock()
    item = MagicMock()
    item.product       = _make_product(price="600.00", stock=10)
    item.product.price = Decimal("600.00")
    item.quantity      = 1
    db.query.return_value.options.return_value.filter.return_value.all.return_value = [item]

    cart = get_cart(db, user_id=1)
    assert cart["delivery_charge"] == Decimal("0")
    assert cart["total"] == Decimal("600.00")


def test_delivery_charge_when_below_threshold():
    """Cart total < 499 → delivery = 49"""
    db   = MagicMock()
    item = MagicMock()
    item.product       = _make_product(price="200.00", stock=10)
    item.product.price = Decimal("200.00")
    item.quantity      = 1
    db.query.return_value.options.return_value.filter.return_value.all.return_value = [item]

    cart = get_cart(db, user_id=1)
    assert cart["delivery_charge"] == DELIVERY_CHARGE
    assert cart["total"] == Decimal("200.00") + DELIVERY_CHARGE


def test_add_to_cart_out_of_stock_raises():
    db      = MagicMock()
    product = _make_product(stock=0)
    db.query.return_value.filter.return_value.first.return_value = product
    with pytest.raises(HTTPException) as exc:
        add_to_cart(db, user_id=1, product_id=1, quantity=1)
    assert exc.value.status_code == 400
    assert "stock" in exc.value.detail.lower()


def test_add_to_cart_product_not_found_raises():
    db = MagicMock()
    db.query.return_value.filter.return_value.first.return_value = None
    with pytest.raises(HTTPException) as exc:
        add_to_cart(db, user_id=1, product_id=99, quantity=1)
    assert exc.value.status_code == 404
