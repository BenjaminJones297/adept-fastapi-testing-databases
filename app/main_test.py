import pytest
from httpx import AsyncClient

from .main import app


# you shouldn't have to change this test at all
# once you clear the test database before every 
# test run, this test will reliably pass
async def test_create_user():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        response = await ac.post("/users", json={
            "email": "user@example.com",
            "name": "Example User"
        })

    assert response.status_code == 201
    assert response.json()["id"] is not None
