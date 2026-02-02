from fastapi import FastAPI,Depends
from models import Product
from database import Session_local,engine
import database_models
from sqlalchemy.orm import Session

app = FastAPI()

database_models.Base.metadata.create_all(bind=engine)

Products=[
    Product(id=1, name="Laptop", description="A high-performance laptop", price=999.99, quantity=10),
    Product(id=2, name="Smartphone", description="A latest model smartphone", price=699.99, quantity=25),
    Product(id=3, name="Headphones", description="Noise-cancelling headphones", price=199.99, quantity=15),
    Product(id=4, name="Monitor", description="4K UHD Monitor", price=399.99, quantity=8),
]

def get_db():
  db=Session_local()
  try:
    yield db
  finally:
    db.close()

def init_db():
  db=Session_local()
  count= db.query(database_models.Product).count()
  if count==0:
    for product in Products:
      db.add(database_models.Product(**product.model_dump()))
    db.commit()

init_db()
@app.get("/products/")
def get_all_products(db : Session = Depends(get_db)): 
    db_products=db.query(database_models.Product).all()
    return db_products

@app.get("/product/{id}")
def get_product_by_id(id:int):
  for product in Products:
    if product.id == id:
      return product
  return {"error": "Product not found"}

@app.post("/product/")
def add_product(product: Product):
    Products.append(product)
    return product

@app.put('/product')
def update_product(id: int, product: Product):
    for i in range(len(Products)):
        if Products[i].id == id:
            Products[i] = product
            return "product successfully updated"  
    return "product wasn't found"

@app.delete('/product/{id}')
def delete_product(id: int):
  for i in range(len(Products)):
    if Products[i].id==id:
      del Products[i]
      return "product deleted"

  return "product wasnt found"