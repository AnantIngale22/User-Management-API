# test_main.py
import pytest


@pytest.mark.asyncio
async def test_root(client):
    response = await client.get("/")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy", "message": "User Management API is running"}

@pytest.mark.asyncio
async def test_register(client):
    payload = {
        "username": "pytest_user2", 
        "email": "pytest2@example.com",
        "password": "testpassword"
    }
    response = await client.post("/auth/", json=payload)
    assert response.status_code in [201, 400]

@pytest.mark.asyncio  
async def test_login(client):
    payload = {
        "username": "pytest_user",
        "password": "testpassword"
    }
    response = await client.post("/auth/token", data=payload)
    assert response.status_code in [200, 401]
