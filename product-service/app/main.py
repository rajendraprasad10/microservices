from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Product Service")

products = {
    1: {
        "id": 1,
        "name": "Laptop",
        "price": 50000,
        "stock": 10
    }
}

class Product(BaseModel):
    name: str
    price: float
    stock: int


@app.get("/")
def health():
    return {"service": "product-service", "status": "running"}


@app.get("/products/{product_id}")
def get_product(product_id: int):
    return products.get(product_id, {"error": "Product not found"})


@app.post("/products")
def create_product(product: Product):
    product_id = len(products) + 1

    products[product_id] = {
        "id": product_id,
        "name": product.name,
        "price": product.price,
        "stock": product.stock
    }

    return products[product_id]
