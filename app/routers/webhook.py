import hmac
import hashlib
from fastapi import APIRouter, Header, HTTPException, Depends, Request
from ..crud import update_order_status
from ..database import get_session
from sqlmodel import Session
import os

router = APIRouter()

@router.post("/payment")
async def payment_webhook(
    request: Request,
    session: Session = Depends(get_session),
    x_signature: str = Header(...)
):
    body = await request.body()
    secret = os.getenv("WEBHOOK_SECRET", "")
    computed = hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()

    if not hmac.compare_digest(computed, x_signature):
        raise HTTPException(status_code=403, detail="Invalid signature")

    payload = await request.json()
    order_id = payload.get("order_id")
    update_order_status(session, order_id, status="PAID")
    return {"status": "ok"}
