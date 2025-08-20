from fastapi import APIRouter, Depends
from sqlmodel import Session
from ..database import get_session
from ..models import Product
from ..crud import create_product, list_products, get_product

router = APIRouter()

@router.post("/", response_model=Product, status_code=201)
def add_product(product: Product, session: Session = Depends(get_session)):
    return create_product(session, product)


@router.get("/", response_model=list[Product])
def read_products(session: Session = Depends(get_session)):
    return list_products(session)

@router.get("/{product_id}", response_model=Product)
def read_product(product_id: int, session: Session = Depends(get_session)):
    return get_product(session, product_id)

@router.put("/{product_id}", response_model=Product)
def update_product(product_id: int, data: Product, session: Session = Depends(get_session)):
    db_product = get_product(session, product_id)
    # full update only
    db_product.sku = data.sku
    db_product.name = data.name
    db_product.price = data.price
    db_product.stock = data.stock
    session.add(db_product)
    session.commit()
    session.refresh(db_product)
    return db_product

@router.delete("/{product_id}", status_code=204)
def delete_product(product_id: int, session: Session = Depends(get_session)):
    db_product = get_product(session, product_id)
    session.delete(db_product)
    session.commit()
