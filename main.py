from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from models import Product
from database import product_collection

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins = ["*"],
    allow_methods = ["*"],
    allow_headers = ["*"]
)

# @app.get("/")
# def greet():
#     return "Welcome to Telusko Trac"

# @app.get("/about")
# def about():
#     return "About Telusko Trac"

# products = [
#     Product(id = 1, name = "Phone", description = "A smartphone", price = 699.99, quantity = 50),
#     Product(id = 2, name = "Laptop", description = "A powerful laptop", price = 999.99, quantity = 30),
#     Product(id = 3, name = "Pen", description = "A blue-ink pen", price = 1.99, quantity = 100),
#     Product(id = 4, name = "Table", description = "A wooden table", price = 199.99, quantity = 20)
# ]

# GET ALL method -- To get all products
@app.get("/products")
def get_all_products():
    products = []
    for product in product_collection.find({}, {"_id": 0}):
        products.append(product)
    return products

# GET method -- To get product by id
@app.get("/product/{id}")
def get_product_by_id(id: int):
    product = product_collection.find_one({"id": id}, {"_id": 0})
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product

# POST method -- To add a new product
@app.post("/products")
def add_product(product: Product):
    product_collection.insert_one(product.model_dump())
    return product

# PUT method -- To update an existing product
@app.put("/products/{id}")
def update_product(id: int, product: Product):
    result = product_collection.update_one(
        {"id": id},
        {"$set": product.model_dump()}
    )
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Product not found")

    return product

# DELETE method -- To delete a product
@app.delete("/products/{id}")
def delete_product(id: int):
    deleted = product_collection.find_one_and_delete(
        {"id": id},
        {"_id": 0}
    )
    if not deleted:
        raise HTTPException(status_code=404, detail="Product not found")
    return deleted