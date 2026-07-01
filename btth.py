from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI()

products = [
    {"id": 1, "name": "Keyboard", "price": 500000.0},
    {"id": 2, "name": "Mouse", "price": 300000.0}
]

class Product(BaseModel):
    id: int
    name: str
    price: float

@app.post("/products", status_code=status.HTTP_201_CREATED)
def create_product(product: Product):

    if product.name.strip() == "":
        raise HTTPException(
            status_code=400,
            detail="Product name cannot be empty"
        )

    if product.price <= 0:
        raise HTTPException(
            status_code=400,
            detail="Product price must be greater than 0"
        )

    for p in products:
        if p["id"] == product.id:
            raise HTTPException(
                status_code=400,
                detail="Product ID already exists"
            )

    products.append(product.model_dump())
    return product

@app.get("/products")
def get_products():
    return products

@app.delete("/products/{product_id}")
def delete_product(product_id: int):
    for index, product in enumerate(products):
        if product["id"] == product_id:
            products.pop(index)
            return {"message": "Success"}

    raise HTTPException(
        status_code=404,
        detail="Product not found"
    )