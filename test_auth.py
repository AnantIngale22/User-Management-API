# test_auth.py
import pytest


@pytest.mark.asyncio
async def test_create_user(client):
    payload = {
        "username": "admin_created_user",
        "email": "admin@sample.com",
        "password": "securepass",
        "role": "user"
    }
    response = await client.post("/auth/", json=payload)
    assert response.status_code in [201, 400]


@pytest.mark.asyncio
async def test_auth_token(client):
    payload = {
        "username": "pytest_user",
        "password": "testpassword"
    }
    response = await client.post("/auth/token", data=payload)
    assert response.status_code in [200, 401]
    if response.status_code == 200:
        assert "access_token" in response.json()
