from sqlalchemy import or_, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

import models
import schemas


def get_products(db: Session, keyword: str | None = None) -> list[models.Product]:
    stmt = select(models.Product).order_by(models.Product.id.desc())
    if keyword:
        like_keyword = f"%{keyword}%"
        stmt = stmt.where(
            or_(
                models.Product.name.like(like_keyword),
                models.Product.sku.like(like_keyword),
            )
        )
    return list(db.scalars(stmt).all())


def create_product(db: Session, product: schemas.ProductCreate) -> models.Product:
    db_product = models.Product(**product.model_dump())
    db.add(db_product)
    try:
        db.commit()
    except IntegrityError as exc:
        db.rollback()
        raise ValueError("SKU 已存在") from exc

    db.refresh(db_product)
    return db_product


def get_product_by_id(db: Session, product_id: int) -> models.Product | None:
    return db.get(models.Product, product_id)


def create_purchase(
    db: Session,
    purchase: schemas.OrderCreate,
) -> tuple[models.PurchaseOrder, int]:
    product = get_product_by_id(db, purchase.product_id)
    if product is None:
        raise ValueError("商品不存在")

    order = models.PurchaseOrder(**purchase.model_dump())
    product.stock += purchase.quantity

    db.add(order)
    db.commit()
    db.refresh(order)
    db.refresh(product)

    return order, product.stock


def create_sale(
    db: Session,
    sale: schemas.OrderCreate,
) -> tuple[models.SaleOrder, int]:
    product = get_product_by_id(db, sale.product_id)
    if product is None:
        raise ValueError("商品不存在")

    if product.stock < sale.quantity:
        raise ValueError("库存不足")

    order = models.SaleOrder(**sale.model_dump())
    product.stock -= sale.quantity

    db.add(order)
    db.commit()
    db.refresh(order)
    db.refresh(product)

    return order, product.stock
