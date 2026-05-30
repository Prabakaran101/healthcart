from decimal import Decimal
import uuid
from sqlalchemy.orm import Session, joinedload
from sqlalchemy import func
from fastapi import HTTPException
from app.models.models import Order, OrderItem, Product, OrderStatus, User
from app.services.cart_service import get_cart, clear_cart, DELIVERY_FREE_ABOVE, DELIVERY_CHARGE


def place_order(db: Session, user_id: int, delivery_address: str,
                payment_method="cod", notes=None) -> Order:
    cart = get_cart(db, user_id)
    if not cart["items"]:
        raise HTTPException(status_code=400, detail="Cart is empty")

    subtotal    = Decimal("0")
    order_lines = []
    for ci in cart["items"]:
        product = db.query(Product).filter(Product.id == ci["product"].id).with_for_update().first()
        if not product or not product.is_active:
            raise HTTPException(status_code=400, detail=f"'{ci['product'].name}' unavailable")
        if product.stock < ci["quantity"]:
            raise HTTPException(status_code=400, detail=f"Insufficient stock for '{product.name}'")
        line_total = Decimal(str(product.price)) * ci["quantity"]
        subtotal  += line_total
        order_lines.append((product, ci["quantity"], line_total))

    delivery = Decimal("0") if subtotal >= DELIVERY_FREE_ABOVE else DELIVERY_CHARGE
    order = Order(order_ref=str(uuid.uuid4()), user_id=user_id,
                  subtotal=subtotal, delivery_charge=delivery,
                  total_amount=subtotal + delivery,
                  delivery_address=delivery_address,
                  payment_method=payment_method, notes=notes)
    db.add(order); db.flush()

    for product, qty, line_total in order_lines:
        db.add(OrderItem(order_id=order.id, product_id=product.id,
                         product_name=product.name, price=product.price,
                         quantity=qty, subtotal=line_total))
        product.stock -= qty

    db.commit()
    clear_cart(db, user_id)
    db.refresh(order)
    return order


def get_user_orders(db: Session, user_id: int, page=1, per_page=10):
    q = (db.query(Order).options(joinedload(Order.items))
         .filter(Order.user_id == user_id).order_by(Order.created_at.desc()))
    total  = q.count()
    orders = q.offset((page-1)*per_page).limit(per_page).all()
    return {"data": orders, "total": total, "page": page,
            "pages": max(1, (total+per_page-1)//per_page)}


def get_all_orders(db: Session, page=1, per_page=20, status=None):
    q = db.query(Order).options(joinedload(Order.items))
    if status:
        q = q.filter(Order.status == status)
    q      = q.order_by(Order.created_at.desc())
    total  = q.count()
    orders = q.offset((page-1)*per_page).limit(per_page).all()
    return {"data": orders, "total": total, "page": page,
            "pages": max(1, (total+per_page-1)//per_page)}


def update_order_status(db: Session, order_id: int, new_status: OrderStatus) -> Order:
    order = db.query(Order).filter(Order.id == order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    order.status = new_status; db.commit(); db.refresh(order)
    return order


def get_admin_stats(db: Session) -> dict:
    from datetime import date
    today       = date.today()
    month_start = today.replace(day=1)

    def revenue(start):
        return Decimal(str(
            db.query(func.coalesce(func.sum(Order.total_amount), 0))
            .filter(Order.status != OrderStatus.cancelled,
                    Order.created_at >= start).scalar()))

    low_stock    = (db.query(Product).filter(Product.is_active == True, Product.stock <= 10)
                    .order_by(Product.stock).limit(5).all())
    recent_orders = (db.query(Order).options(joinedload(Order.items))
                     .order_by(Order.created_at.desc()).limit(5).all())

    return {
        "total_users":    db.query(func.count(User.id)).scalar(),
        "total_products": db.query(func.count(Product.id)).filter(Product.is_active == True).scalar(),
        "total_orders":   db.query(func.count(Order.id)).scalar(),
        "pending_orders": db.query(func.count(Order.id)).filter(Order.status == OrderStatus.pending).scalar(),
        "revenue_today":  revenue(today),
        "revenue_month":  revenue(month_start),
        "low_stock":      low_stock,
        "recent_orders":  recent_orders,
    }
