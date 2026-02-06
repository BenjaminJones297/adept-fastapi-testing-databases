from httpx import AsyncClient, ASGITransport

from app.main import app


# you shouldn't have to change this test at all
# once you clear the test database before every
# test run, this test will reliably pass
async def test_create_user():
    async with AsyncClient(
        transport=ASGITransport(app=app), base_url="http://test"
    ) as client:
        response = await client.post(
            "/users/", json={"email": "user2@example.com", "name": "Example User2"}
        )

    assert response.status_code == 201
    assert response.json()["id"] is not None
