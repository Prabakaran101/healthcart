from sqlalchemy import (Column, Integer, String, Text, Numeric, Boolean,
                        ForeignKey, DateTime, Enum, JSON, Index)
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import enum
from app.database import Base


class UserRole(str, enum.Enum):
    customer = "customer"
    admin    = "admin"


class OrderStatus(str, enum.Enum):
    pending   = "pending"
    confirmed = "confirmed"
    shipped   = "shipped"
    delivered = "delivered"
    cancelled = "cancelled"


class ProductCategory(str, enum.Enum):
    vitamins_supplements = "vitamins_supplements"
    prescription_drugs   = "prescription_drugs"
    otc_medicines        = "otc_medicines"
    medical_devices      = "medical_devices"
    personal_care        = "personal_care"
    baby_care            = "baby_care"
    diabetes_care        = "diabetes_care"
    ayurvedic            = "ayurvedic"


class User(Base):
    __tablename__ = "users"
    id            = Column(Integer, primary_key=True, index=True)
    full_name     = Column(String(100), nullable=False)
    email         = Column(String(150), unique=True, nullable=False, index=True)
    phone         = Column(String(20))
    password_hash = Column(String(255), nullable=False)
    role          = Column(Enum(UserRole), default=UserRole.customer, nullable=False)
    address       = Column(Text)
    is_active     = Column(Boolean, default=True, nullable=False)
    created_at    = Column(DateTime(timezone=True), server_default=func.now())
    updated_at    = Column(DateTime(timezone=True), onupdate=func.now())
    cart_items    = relationship("CartItem", back_populates="user", cascade="all, delete")
    orders        = relationship("Order",    back_populates="user", cascade="all, delete")


class Product(Base):
    __tablename__ = "products"
    id            = Column(Integer, primary_key=True, index=True)
    name          = Column(String(200), nullable=False, index=True)
    slug          = Column(String(220), unique=True, nullable=False, index=True)
    brand         = Column(String(100))
    category      = Column(Enum(ProductCategory), nullable=False, index=True)
    description   = Column(Text)
    ingredients   = Column(Text)
    dosage        = Column(String(200))
    manufacturer  = Column(String(150))
    price         = Column(Numeric(10, 2), nullable=False)
    mrp           = Column(Numeric(10, 2))
    discount_pct  = Column(Numeric(5, 2), default=0)
    stock         = Column(Integer, default=0, nullable=False)
    unit          = Column(String(50))
    image_url     = Column(String(500))
    is_active     = Column(Boolean, default=True, nullable=False)
    requires_rx   = Column(Boolean, default=False)
    tags          = Column(JSON)
    rating        = Column(Numeric(3, 2), default=0)
    review_count  = Column(Integer, default=0)
    created_at    = Column(DateTime(timezone=True), server_default=func.now())
    updated_at    = Column(DateTime(timezone=True), onupdate=func.now())
    cart_items    = relationship("CartItem",  back_populates="product")
    order_items   = relationship("OrderItem", back_populates="product")
    __table_args__ = (Index("ix_products_category_active", "category", "is_active"),)


class CartItem(Base):
    __tablename__ = "cart_items"
    id         = Column(Integer, primary_key=True, index=True)
    user_id    = Column(Integer, ForeignKey("users.id",    ondelete="CASCADE"), nullable=False)
    product_id = Column(Integer, ForeignKey("products.id", ondelete="CASCADE"), nullable=False)
    quantity   = Column(Integer, nullable=False, default=1)
    added_at   = Column(DateTime(timezone=True), server_default=func.now())
    user       = relationship("User",    back_populates="cart_items")
    product    = relationship("Product", back_populates="cart_items")
    __table_args__ = (Index("uix_cart_user_product", "user_id", "product_id", unique=True),)


class Order(Base):
    __tablename__ = "orders"
    id               = Column(Integer, primary_key=True, index=True)
    order_ref        = Column(String(36), unique=True, nullable=False, index=True)
    user_id          = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    status           = Column(Enum(OrderStatus), default=OrderStatus.pending, nullable=False)
    subtotal         = Column(Numeric(10, 2), nullable=False)
    discount_amount  = Column(Numeric(10, 2), default=0)
    delivery_charge  = Column(Numeric(10, 2), default=0)
    total_amount     = Column(Numeric(10, 2), nullable=False)
    delivery_address = Column(Text, nullable=False)
    payment_method   = Column(String(50), default="cod")
    notes            = Column(Text)
    created_at       = Column(DateTime(timezone=True), server_default=func.now())
    updated_at       = Column(DateTime(timezone=True), onupdate=func.now())
    user             = relationship("User",      back_populates="orders")
    items            = relationship("OrderItem", back_populates="order", cascade="all, delete")


class OrderItem(Base):
    __tablename__ = "order_items"
    id           = Column(Integer, primary_key=True, index=True)
    order_id     = Column(Integer, ForeignKey("orders.id",    ondelete="CASCADE"), nullable=False)
    product_id   = Column(Integer, ForeignKey("products.id",  ondelete="SET NULL"), nullable=True)
    product_name = Column(String(200), nullable=False)
    price        = Column(Numeric(10, 2), nullable=False)
    quantity     = Column(Integer, nullable=False)
    subtotal     = Column(Numeric(10, 2), nullable=False)
    order        = relationship("Order",   back_populates="items")
    product      = relationship("Product", back_populates="order_items")
