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
def get_product_by_id(id:int,db : Session = Depends(get_db)):
  db_product = db.query(database_models.Product).filter(database_models.Product.id==id).first()
  if db_product:
    return db_product
  else:
    return {"error": "Product not found"}

@app.post("/product/")
def add_product(product: Product, db : Session = Depends(get_db)):
    db.add(database_models.Product(**product.model_dump()))
    db.commit()
    return product

@app.put('/product')
def update_product(id: int, product: Product,db : Session = Depends(get_db)):
  db_product = db.query(database_models.Product).filter(database_models.Product.id==id).first()
  if db_product:
    db_product.name=product.name # type: ignore
    db_product.description = product.description # type: ignore
    db_product.price=product.price # type: ignore
    db_product.quantity=product.quantity # type: ignore
    db.commit()
    return "product updated"
  else:   
    return "product wasn't found"

@app.delete('/product/{id}')
def delete_product(id: int,db : Session = Depends(get_db)):
  db_product = db.query(database_models.Product).filter(database_models.Product.id==id).first()
  if db_product:
    db.delete(db_product)
    db.commit()
    return "product deleted"
  else:
    return "product wasnt found"