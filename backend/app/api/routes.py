from fastapi import APIRouter, Depends, Query, HTTPException
from sqlalchemy.orm import Session
from typing import Optional
from app.database import get_db
from app.middleware.auth import get_current_user, require_admin
from app.models.models import User, Order, OrderStatus
from app.services import auth_service, product_service, cart_service, order_service
from app.schemas.schemas import (
    RegisterRequest, LoginRequest, RefreshRequest, TokenResponse,
    UserOut, UserUpdate, ProductCreate, ProductOut, ProductListResponse,
    AddToCartRequest, UpdateCartRequest, CartResponse,
    PlaceOrderRequest, OrderOut, OrderListResponse, AdminDashboard,
)

router = APIRouter()


# ── Health ────────────────────────────────────────────────────────
@router.get("/health")
def health():
    return {"status": "ok", "service": "healthcart-api"}


# ── Auth ──────────────────────────────────────────────────────────
@router.post("/auth/register", status_code=201)
def register(body: RegisterRequest, db: Session = Depends(get_db)):
    auth_service.register_user(db, body.full_name, body.email,
                                body.password, body.phone, body.address)
    return {"message": "Registration successful. Please log in."}


@router.post("/auth/login", response_model=TokenResponse)
def login(body: LoginRequest, db: Session = Depends(get_db)):
    user = auth_service.authenticate_user(db, body.email, body.password)
    return {"access_token":  auth_service.create_access_token({"sub": str(user.id), "role": user.role.value}),
            "refresh_token": auth_service.create_refresh_token(user.id),
            "token_type": "bearer", "user": user}


@router.post("/auth/refresh")
def refresh(body: RefreshRequest, db: Session = Depends(get_db)):
    payload = auth_service.decode_token(body.refresh_token)
    if payload.get("type") != "refresh":
        raise HTTPException(status_code=401, detail="Invalid token type")
    user = db.query(User).filter(User.id == int(payload["sub"])).first()
    if not user:
        raise HTTPException(status_code=401, detail="User not found")
    return {"access_token":  auth_service.create_access_token({"sub": str(user.id), "role": user.role.value}),
            "refresh_token": auth_service.create_refresh_token(user.id),
            "token_type": "bearer"}


@router.get("/auth/me", response_model=UserOut)
def me(current_user: User = Depends(get_current_user)):
    return current_user


@router.put("/auth/me", response_model=UserOut)
def update_me(body: UserUpdate, current_user: User = Depends(get_current_user),
              db: Session = Depends(get_db)):
    for k, v in body.model_dump(exclude_none=True).items():
        setattr(current_user, k, v)
    db.commit(); db.refresh(current_user)
    return current_user


# ── Products ──────────────────────────────────────────────────────
@router.get("/products", response_model=ProductListResponse)
def list_products(
    page:      int   = Query(1, ge=1),
    per_page:  int   = Query(20, ge=1, le=100),
    category:  Optional[str]   = None,
    search:    Optional[str]   = None,
    min_price: Optional[float] = None,
    max_price: Optional[float] = None,
    in_stock:  bool = True,
    db: Session = Depends(get_db),
):
    return product_service.get_products(db, page, per_page, category, search, min_price, max_price, in_stock)


@router.get("/products/{slug}", response_model=ProductOut)
def get_product(slug: str, db: Session = Depends(get_db)):
    return product_service.get_product_by_slug(db, slug)


@router.post("/products", response_model=ProductOut, status_code=201)
def create_product(body: ProductCreate, _: User = Depends(require_admin),
                   db: Session = Depends(get_db)):
    return product_service.create_product(db, body)


# ── Cart ──────────────────────────────────────────────────────────
@router.get("/cart", response_model=CartResponse)
def get_cart(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    return cart_service.get_cart(db, current_user.id)


@router.post("/cart", status_code=201)
def add_to_cart(body: AddToCartRequest, current_user: User = Depends(get_current_user),
                db: Session = Depends(get_db)):
    cart_service.add_to_cart(db, current_user.id, body.product_id, body.quantity)
    return {"message": "Added to cart"}


@router.patch("/cart/{item_id}")
def update_cart(item_id: int, body: UpdateCartRequest,
                current_user: User = Depends(get_current_user),
                db: Session = Depends(get_db)):
    cart_service.update_cart_item(db, current_user.id, item_id, body.quantity)
    return {"message": "Cart updated"}


@router.delete("/cart/{item_id}")
def remove_cart(item_id: int, current_user: User = Depends(get_current_user),
                db: Session = Depends(get_db)):
    cart_service.remove_from_cart(db, current_user.id, item_id)
    return {"message": "Item removed"}


@router.delete("/cart")
def clear_cart(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    cart_service.clear_cart(db, current_user.id)
    return {"message": "Cart cleared"}


# ── Orders ────────────────────────────────────────────────────────
@router.post("/orders", response_model=OrderOut, status_code=201)
def place_order(body: PlaceOrderRequest, current_user: User = Depends(get_current_user),
                db: Session = Depends(get_db)):
    return order_service.place_order(db, current_user.id, body.delivery_address,
                                      body.payment_method, body.notes)


@router.get("/orders", response_model=OrderListResponse)
def my_orders(page: int = Query(1, ge=1), current_user: User = Depends(get_current_user),
              db: Session = Depends(get_db)):
    return order_service.get_user_orders(db, current_user.id, page)


@router.get("/orders/{order_id}", response_model=OrderOut)
def get_order(order_id: int, current_user: User = Depends(get_current_user),
              db: Session = Depends(get_db)):
    o = db.query(Order).filter(Order.id == order_id, Order.user_id == current_user.id).first()
    if not o:
        raise HTTPException(status_code=404, detail="Order not found")
    return o


# ── Admin ─────────────────────────────────────────────────────────
@router.get("/admin/dashboard", response_model=AdminDashboard)
def admin_dashboard(_: User = Depends(require_admin), db: Session = Depends(get_db)):
    return order_service.get_admin_stats(db)


@router.get("/admin/orders", response_model=OrderListResponse)
def admin_orders(page: int = Query(1, ge=1), status: Optional[str] = None,
                 _: User = Depends(require_admin), db: Session = Depends(get_db)):
    return order_service.get_all_orders(db, page, 20, status)


@router.patch("/admin/orders/{order_id}/status")
def admin_update_order(order_id: int, status: str, _: User = Depends(require_admin),
                        db: Session = Depends(get_db)):
    try:
        s = OrderStatus(status)
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid status")
    return order_service.update_order_status(db, order_id, s)


@router.get("/admin/users")
def admin_users(_: User = Depends(require_admin), db: Session = Depends(get_db)):
    users = db.query(User).order_by(User.created_at.desc()).all()
    return [UserOut.model_validate(u) for u in users]
