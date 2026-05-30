from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List
from decimal import Decimal
from datetime import datetime
from app.models.models import UserRole, OrderStatus, ProductCategory


class RegisterRequest(BaseModel):
    full_name: str = Field(..., min_length=2, max_length=100)
    email:     EmailStr
    password:  str = Field(..., min_length=8)
    phone:     Optional[str] = None
    address:   Optional[str] = None


class LoginRequest(BaseModel):
    email:    EmailStr
    password: str


class RefreshRequest(BaseModel):
    refresh_token: str


class UserOut(BaseModel):
    id: int; full_name: str; email: str; phone: Optional[str]
    role: UserRole; is_active: bool; created_at: datetime
    class Config: from_attributes = True


class UserUpdate(BaseModel):
    full_name: Optional[str] = None
    phone:     Optional[str] = None
    address:   Optional[str] = None


class TokenResponse(BaseModel):
    access_token: str; refresh_token: str; token_type: str = "bearer"; user: UserOut


class ProductOut(BaseModel):
    id: int; name: str; slug: str; brand: Optional[str]; category: ProductCategory
    description: Optional[str]; dosage: Optional[str]; price: Decimal
    mrp: Optional[Decimal]; discount_pct: Decimal; stock: int; unit: Optional[str]
    image_url: Optional[str]; requires_rx: bool; rating: Decimal
    review_count: int; is_active: bool
    class Config: from_attributes = True


class ProductCreate(BaseModel):
    name: str = Field(..., min_length=2); brand: Optional[str] = None
    category: ProductCategory; description: Optional[str] = None
    ingredients: Optional[str] = None; dosage: Optional[str] = None
    manufacturer: Optional[str] = None; price: Decimal = Field(..., gt=0)
    mrp: Optional[Decimal] = None; discount_pct: Decimal = Field(default=0, ge=0, le=100)
    stock: int = Field(..., ge=0); unit: Optional[str] = None
    image_url: Optional[str] = None; requires_rx: bool = False
    tags: Optional[List[str]] = None


class ProductListResponse(BaseModel):
    data: List[ProductOut]; total: int; page: int; pages: int; per_page: int


class CartItemOut(BaseModel):
    id: int; product: ProductOut; quantity: int; subtotal: Decimal
    class Config: from_attributes = True


class CartResponse(BaseModel):
    items: List[CartItemOut]; item_count: int; subtotal: Decimal
    delivery_charge: Decimal; total: Decimal


class AddToCartRequest(BaseModel):
    product_id: int; quantity: int = Field(default=1, ge=1, le=10)


class UpdateCartRequest(BaseModel):
    quantity: int = Field(..., ge=1, le=10)


class OrderItemOut(BaseModel):
    id: int; product_name: str; price: Decimal; quantity: int; subtotal: Decimal
    class Config: from_attributes = True


class OrderOut(BaseModel):
    id: int; order_ref: str; status: OrderStatus; subtotal: Decimal
    discount_amount: Decimal; delivery_charge: Decimal; total_amount: Decimal
    delivery_address: str; payment_method: str; items: List[OrderItemOut]; created_at: datetime
    class Config: from_attributes = True


class PlaceOrderRequest(BaseModel):
    delivery_address: str = Field(..., min_length=10)
    payment_method:   str = Field(default="cod")
    notes:            Optional[str] = None


class OrderListResponse(BaseModel):
    data: List[OrderOut]; total: int; page: int; pages: int


class AdminDashboard(BaseModel):
    total_users: int; total_products: int; total_orders: int; pending_orders: int
    revenue_today: Decimal; revenue_month: Decimal
    low_stock: List[ProductOut]; recent_orders: List[OrderOut]
