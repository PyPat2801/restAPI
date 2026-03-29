from fastapi import FastAPI
from typing import List, Optional
from pydantic import BaseModel

app = FastAPI(title="Miniprojekt: REST-API verstehen")

# Beispiel-Datenmodell (Pydantic für Validierung)
class Item(BaseModel):
    id: int
    name: str
    description: Optional[str] = None
    price: float

# In-Memory "Datenbank"
items_db = [
    {"id": 1, "name": "Espresso", "price": 2.50},
    {"id": 2, "name": "Latte Macchiato", "price": 3.80}
]

@app.get("/")
def read_root():
    return {"message": "Willkommen bei deiner ersten REST-API!"}

@app.get("/items", response_model=List[Item])
def get_all_items():
    """Gibt alle verfügbaren Items zurück (GET-Anfrage)"""
    return items_db

@app.get("/items/{item_id}")
def get_item(item_id: int):
    """Sucht ein spezifisches Item anhand seiner ID"""
    for item in items_db:
        if item["id"] == item_id:
            return item
    return {"error": "Item nicht gefunden"}

@app.post("/items")
def create_item(item: Item):
    """Erstellt ein neues Item (POST-Anfrage)"""
    items_db.append(item.dict())
    return {"status": "erfolgreich", "item": item}
