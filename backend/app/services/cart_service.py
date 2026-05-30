from decimal import Decimal
from sqlalchemy.orm import Session, joinedload
from fastapi import HTTPException
from app.models.models import CartItem, Product

DELIVERY_FREE_ABOVE = Decimal("499")
DELIVERY_CHARGE     = Decimal("49")


def get_cart(db: Session, user_id: int) -> dict:
    items = (db.query(CartItem)
             .options(joinedload(CartItem.product))
             .filter(CartItem.user_id == user_id).all())
    enriched = []
    subtotal  = Decimal("0")
    for item in items:
        sub = Decimal(str(item.product.price)) * item.quantity
        subtotal += sub
        enriched.append({"id": item.id, "product": item.product,
                          "quantity": item.quantity, "subtotal": sub})
    delivery = Decimal("0") if subtotal >= DELIVERY_FREE_ABOVE else DELIVERY_CHARGE
    return {"items": enriched, "item_count": len(enriched), "subtotal": subtotal,
            "delivery_charge": delivery, "total": subtotal + delivery}


def add_to_cart(db: Session, user_id: int, product_id: int, quantity: int):
    product = db.query(Product).filter(Product.id == product_id, Product.is_active == True).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    if product.stock < quantity:
        raise HTTPException(status_code=400, detail="Insufficient stock")
    existing = db.query(CartItem).filter(
        CartItem.user_id == user_id, CartItem.product_id == product_id).first()
    if existing:
        new_qty = existing.quantity + quantity
        if product.stock < new_qty:
            raise HTTPException(status_code=400, detail="Insufficient stock")
        existing.quantity = new_qty
        db.commit(); return existing
    item = CartItem(user_id=user_id, product_id=product_id, quantity=quantity)
    db.add(item); db.commit(); return item


def update_cart_item(db: Session, user_id: int, item_id: int, quantity: int):
    item = db.query(CartItem).filter(
        CartItem.id == item_id, CartItem.user_id == user_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Cart item not found")
    item.quantity = quantity; db.commit()


def remove_from_cart(db: Session, user_id: int, item_id: int):
    item = db.query(CartItem).filter(
        CartItem.id == item_id, CartItem.user_id == user_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Cart item not found")
    db.delete(item); db.commit()


def clear_cart(db: Session, user_id: int):
    db.query(CartItem).filter(CartItem.user_id == user_id).delete()
    db.commit()
