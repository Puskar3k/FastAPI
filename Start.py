from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Define a model for the data you expect
class Item(BaseModel):
    name: str
    price: float
    status: bool

# POST endpoint
@app.get("/items/")
def testfunc():
    return {"How does": "this message appear"}
@app.post("/items/")
def create_item(item: Item):
    # item is automatically parsed from JSON in the request body
    return {"message": f"Item '{item.name}' with price {item.price} and status '{item.status}' created!"}
