from fastapi import FastAPI
from .database import create_db_and_tables
from .routers import products, orders
from .routers import webhook



app = FastAPI(
    title="Orders & Inventory API",
    version="1.0.0",
    description="Microservice for managing products, orders and payment confirmation."
)


@app.on_event("startup")
def on_startup():
    create_db_and_tables()

app.include_router(products.router, prefix="/products", tags=["products"])
app.include_router(orders.router, prefix="/orders", tags=["orders"])
app.include_router(webhook.router, prefix="/webhooks", tags=["webhooks"])

@app.get("/")
def root():
    return {"message": "API is running"}
