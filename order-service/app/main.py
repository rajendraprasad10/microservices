from fastapi import FastAPI
from pydantic import BaseModel

from service_client import (
    get_user,
    get_product,
    send_notification
)

app = FastAPI(title="Order Service")

orders = []

class Order(BaseModel):
    user_id: int
    product_id: int
    quantity: int


@app.get("/")
def health():
    return {
        "service": "order-service",
        "status": "running"
    }


@app.post("/orders")
def create_order(order: Order):

    user = get_user(order.user_id)

    if "error" in user:
        return {"error": "Invalid user"}

    product = get_product(order.product_id)

    if "error" in product:
        return {"error": "Invalid product"}

    total_price = product["price"] * order.quantity

    order_data = {
        "user": user,
        "product": product,
        "quantity": order.quantity,
        "total_price": total_price
    }

    orders.append(order_data)

    send_notification(
        f"Order created for {user['name']}"
    )

    return {
        "message": "Order created successfully",
        "order": order_data
    }


@app.get("/orders")
def list_orders():
    return orders
