"""
Simple FastAPI application for devcontainer example
"""

from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn

app = FastAPI(title="DevContainer Example API", version="1.0.0")


class Item(BaseModel):
    name: str
    description: str = None
    price: float
    tax: float = None


@app.get("/")
async def read_root():
    """Root endpoint"""
    return {"message": "Hello from DevContainer!", "status": "running"}


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "service": "devcontainer-example"}


@app.post("/items/")
async def create_item(item: Item):
    """Create a new item"""
    return {"message": f"Item '{item.name}' created successfully", "item": item}


@app.get("/items/{item_id}")
async def read_item(item_id: int, q: str = None):
    """Read an item by ID"""
    return {"item_id": item_id, "q": q}


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
