from fastapi import FastAPI

from models import product
app = FastAPI()

@app.get("/")
def greet():
    return "Hello world!"


products = [
    product(id=1, name="Laptop", price=999.99),
    product(id=2, name="Smartphone", price=499.99),
    product(id=3, name="Wireless Headphones", price=199.50),
    product(id=4, name="Mechanical Keyboard", price=129.99),
    product(id=5, name="Gaming Mouse", price=59.99),
    product(id=6, name="Monitor", price=249.00),
    product(id=7, name="External Hard Drive", price=89.95),
    product(id=8, name="Desk Chair", price=299.00),
    product(id=9, name="USB-C Hub", price=45.00),
    product(id=10, name="Webcam", price=79.99)
]
@app.get("/products")
def get_products():
    return products

@app.get("/products/{id}")
def get_product(id: int):
    for product in products:
        if product.id == id:
            return product
    return "Product not found"


@app.post("/products")
def add_product(product: product):  
    products.append(product)
    return {"message": "Product added successfully", "product": product}

@app.put("/product")
def update_product(id: int, updated_product: product):
    for index, product in enumerate(products):
        if product.id == id:
            products[index] = updated_product
            return {"message": "Product updated successfully", "product": updated_product}
    return "Product not found"

@app.delete("/products/{id}")
def delete_product(id: int):
    for index, product in enumerate(products):
        if product.id == id:
            del products[index]
            return {"message": "Product deleted successfully"}
    return "Product not found"