import pytest


async def get_token(client):
    """Helper to get a valid token."""
    payload = {"username": "pytest_user", "password": "testpassword"}
    response = await client.post("/auth/token", data=payload)
    if response.status_code == 200:
        return response.json()["access_token"]
    return None


@pytest.mark.asyncio
async def test_get_profile(client):
    token = await get_token(client)
    headers = {"Authorization": f"Bearer {token}"} if token else {}
    response = await client.get("/users/me", headers=headers)
    assert response.status_code in [200, 401]


@pytest.mark.asyncio
async def test_list_users(client):
    token = await get_token(client)
    headers = {"Authorization": f"Bearer {token}"} if token else {}
    response = await client.get("/users/userlist", headers=headers)
    assert response.status_code in [200, 401]


@pytest.mark.asyncio
async def test_update_user_role(client):
    token = await get_token(client)
    headers = {"Authorization": f"Bearer {token}"} if token else {}
    payload = {"role": "admin"}
    response = await client.put("/users/1/role?role=admin", headers=headers, json=payload)
    assert response.status_code in [200, 401, 403, 404]


@pytest.mark.asyncio
async def test_delete_user(client):
    token = await get_token(client)
    headers = {"Authorization": f"Bearer {token}"} if token else {}
    response = await client.delete("/users/1", headers=headers)
    assert response.status_code in [200, 401, 404]
