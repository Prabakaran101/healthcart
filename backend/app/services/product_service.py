from sqlalchemy.orm import Session
from sqlalchemy import or_, func
from fastapi import HTTPException
from typing import Optional
import re
from app.models.models import Product, ProductCategory
from app.schemas.schemas import ProductCreate


def slugify(name: str) -> str:
    s = name.lower().strip()
    s = re.sub(r"[^\w\s-]", "", s)
    s = re.sub(r"[\s_-]+", "-", s)
    return s


def get_products(db: Session, page=1, per_page=20, category=None,
                 search=None, min_price=None, max_price=None, in_stock=True):
    q = db.query(Product).filter(Product.is_active == True)
    if category:
        q = q.filter(Product.category == category)
    if search:
        pat = f"%{search}%"
        q = q.filter(or_(Product.name.ilike(pat), Product.brand.ilike(pat),
                         Product.description.ilike(pat)))
    if min_price is not None:
        q = q.filter(Product.price >= min_price)
    if max_price is not None:
        q = q.filter(Product.price <= max_price)
    if in_stock:
        q = q.filter(Product.stock > 0)
    total  = q.count()
    items  = q.order_by(Product.name).offset((page-1)*per_page).limit(per_page).all()
    return {"data": items, "total": total, "page": page,
            "pages": max(1, (total + per_page - 1) // per_page), "per_page": per_page}


def get_product_by_slug(db: Session, slug: str) -> Product:
    p = db.query(Product).filter(Product.slug == slug, Product.is_active == True).first()
    if not p:
        raise HTTPException(status_code=404, detail="Product not found")
    return p


def create_product(db: Session, data: ProductCreate) -> Product:
    slug = slugify(data.name)
    if db.query(Product).filter(Product.slug == slug).first():
        slug = f"{slug}-{db.query(func.count(Product.id)).scalar()}"
    product = Product(**data.model_dump(exclude_none=True), slug=slug)
    db.add(product); db.commit(); db.refresh(product)
    return product
