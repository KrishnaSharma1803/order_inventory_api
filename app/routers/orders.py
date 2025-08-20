from fastapi import APIRouter, Depends
from sqlmodel import Session
from ..database import get_session
from ..models import Order, OrderStatus
from ..crud import create_order, update_order_status

router = APIRouter()

@router.post("/", response_model=Order)
def place_order(order: Order, session: Session = Depends(get_session)):
    return create_order(session, order)

@router.patch("/{order_id}", response_model=Order)
def change_status(order_id: int, status: OrderStatus, session: Session = Depends(get_session)):
    return update_order_status(session, order_id, status)
