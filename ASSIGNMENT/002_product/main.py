from fastapi import FastAPI, Body
from pydantic import BaseModel

app = FastAPI()


products = [
    {
        "id": 1,
        "price": 45000,
        "name": "Laptop",
        "category": "Electronics"
    },
    {
        "id": 2,
        "price": 15000,
        "name": "Smartphone",
        "category": "Electronics"
    },
    {
        "id": 3,
        "price": 2500,
        "name": "Keyboard",
        "category": "Accessories"
    },
    {
        "id": 4,
        "price": 1800,
        "name": "Mouse",
        "category": "Accessories"
    },
    {
        "id": 5,
        "price": 3500,
        "name": "Headphones",
        "category": "Audio"
    },
    {
        "id": 6,
        "price": 1200,
        "name": "Backpack",
        "category": "Bags"
    },
    {
        "id": 7,
        "price": 800,
        "name": "Water Bottle",
        "category": "Lifestyle"
    },
    {
        "id": 8,
        "price": 22000,
        "name": "Tablet",
        "category": "Electronics"
    },
    {
        "id": 9,
        "price": 6000,
        "name": "Smart Watch",
        "category": "Wearables"
    },
    {
        "id": 10,
        "price": 3000,
        "name": "Mechanical Keyboard",
        "category": "Accessories"
    }
]


class Product(BaseModel):
    id: int
    price: int
    name: str
    category: str

@app.get("/products")
def see_product():
    return products       

@app.post("/products")
def new_product(product: Product):
    products.append(product)
    return {
        "message": "product added successfully",
        "product_id": product.id,
        "product_price": product.price,
        "product_name": product.name,
        "product_category": product.category
    }

@app.get("/products/id/{product_id}")
def get_productbyid(product_id: int):
    for product in products:
        if product["id"] == product_id:
            return product
    else:
        return{
            "message": "product not found"
        }



@app.get("/products/category/{product_category}")
def get_productbyid(product_category: str):
    res = []
    for product in products:
        if product["category"] == product_category:
            res.append(product)
    if len(res) == 0:
        return{
            "message": "product not found"
        }
    else:
        return res
        