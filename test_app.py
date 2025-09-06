"""
Test file for the FastAPI application
"""

import pytest
from fastapi.testclient import TestClient
from app import app

client = TestClient(app)


def test_read_root():
    """Test the root endpoint"""
    response = client.get("/")
    assert response.status_code == 200
    assert "message" in response.json()
    assert response.json()["message"] == "Hello from DevContainer!"


def test_health_check():
    """Test the health check endpoint"""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_create_item():
    """Test creating an item"""
    item_data = {
        "name": "Test Item",
        "description": "A test item",
        "price": 10.99,
        "tax": 1.10,
    }
    response = client.post("/items/", json=item_data)
    assert response.status_code == 200
    assert "message" in response.json()


def test_read_item():
    """Test reading an item"""
    response = client.get("/items/1?q=test")
    assert response.status_code == 200
    assert response.json()["item_id"] == 1
    assert response.json()["q"] == "test"
