from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from models import Product
from database import Session, engine
import database_models
from sqlalchemy.orm import Session as SessionType

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"]
)

database_models.Base.metadata.create_all(bind=engine)   

@app.get("/")
def greet():
    return("Welcome to my demo")

products = [
    Product(id=1, name="phone", description="A smartphone with 4GB RAM", price=299, quantity=50),
    Product(id=2, name="laptop", description="A laptop with 16GB RAM", price=999, quantity=30),
    Product(id=5, name="tablet", description="A tablet with 8GB RAM", price=499, quantity=20),
    Product(id=6, name="smartwatch", description="A smartwatch with various features", price=199, quantity=100),
]

def get_db():
    db = Session()
    try:
        yield db
    finally:
        db.close()

def init_db():
    db = Session()
    
    count = db.query(database_models.Product).count
    
    if count == 0:
        for product in products:
            db.add(database_models.Product(**product.model_dump()))
        db.commit()
    
init_db()        

@app.get("/products")
def get_all_products(db: SessionType = Depends(get_db)):
    db_products = db.query(database_models.Product).all()
    return db_products

@app.get("/products/{id}")
def get_product_by_id(id: int, db: SessionType = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
         return db_product

    return "Product not found"

@app.post("/products")
def add_product(product: Product, db: SessionType = Depends(get_db)):
    db.add(database_models.Product(**product.model_dump()))
    db.commit()
    return product

@app.put("/products/{id}")
def update_product(id: int, product:Product, db: SessionType = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        db_product.name = product.name
        db_product.description = product.description
        db_product.price = product.price
        db_product.quantity = product.quantity
        db.commit()
        return "Product Updated"
    else:
        return "No Product found"


@app.delete("/products")
def delete_product(id: int, db: SessionType = Depends(get_db)):
        db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
        if db_product:
            db.delete(db_product)
            db.commit()
            return "Product Deleted"
        else:
            return "Product not found"
        

    
