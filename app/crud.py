from fastapi import HTTPException
from sqlmodel import Session, select
from .models import Product, Order, OrderStatus

def create_product(session: Session, product: Product):
    existing = session.exec(select(Product).where(Product.sku == product.sku)).first()
    if existing:
        raise HTTPException(status_code=400, detail="SKU already exists")
    session.add(product)
    session.commit()
    session.refresh(product)
    return product

def get_product(session: Session, product_id: int):
    product = session.get(Product, product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product

def list_products(session: Session):
    return session.exec(select(Product)).all()

def create_order(session: Session, order: Order):
    product = session.get(Product, order.product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    if product.stock < order.quantity:
        raise HTTPException(status_code=400, detail="Not enough stock")
    product.stock -= order.quantity
    session.add(order)
    session.commit()
    session.refresh(order)
    return order

def update_order_status(session: Session, order_id: int, status: OrderStatus):
    order = session.get(Order, order_id)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    order.status = status
    session.add(order)
    session.commit()
    session.refresh(order)
    return order
