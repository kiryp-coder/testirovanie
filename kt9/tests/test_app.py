import random

import httpx
import pytest

from app import app


def make_client():
    transport = httpx.ASGITransport(app=app)
    client = httpx.AsyncClient(transport=transport, base_url="http://testserver/api")
    return client


def make_user_data():
    username = "user_" + str(random.randint(100000, 999999))
    user_data = {
        "username": username,
        "password": "testpass",
        "email": username + "@example.com",
        "name": "Test User",
    }
    return user_data


async def register_user(client):
    user_data = make_user_data()
    response = await client.post("/register", json=user_data)
    user_data["token"] = response.json()["access_token"]
    return user_data


def auth_header(token):
    return {"Authorization": "Bearer " + token}


@pytest.mark.asyncio
async def test_register(event_loop):
    async with make_client() as client:
        user_data = make_user_data()

        response = await client.post("/register", json=user_data)

        assert response.status_code == 201
        assert "access_token" in response.json()


@pytest.mark.asyncio
async def test_login(event_loop):
    async with make_client() as client:
        user = await register_user(client)

        response = await client.post("/login", json={"username": user["username"], "password": user["password"]})

        assert response.status_code == 200
        assert "access_token" in response.json()


@pytest.mark.asyncio
async def test_get_profile(event_loop):
    async with make_client() as client:
        user = await register_user(client)

        response = await client.get("/profile", headers=auth_header(user["token"]))

        assert response.status_code == 200
        assert response.json()["username"] == user["username"]
        assert response.json()["email"] == user["email"]
        assert response.json()["name"] == "Test User"


@pytest.mark.asyncio
async def test_update_profile(event_loop):
    async with make_client() as client:
        user = await register_user(client)
        new_data = {"email": "new_" + user["email"], "name": "Test User 2"}

        response = await client.put("/profile", headers=auth_header(user["token"]), json=new_data)

        assert response.status_code == 200
        assert response.json()["email"] == "new_" + user["email"]
        assert response.json()["name"] == "Test User 2"

        profile = await client.get("/profile", headers=auth_header(user["token"]))
        assert profile.json()["name"] == "Test User 2"


@pytest.mark.asyncio
async def test_register_same_username_twice_returns_409(event_loop):
    async with make_client() as client:
        user = await register_user(client)
        other_user = make_user_data()
        other_user["username"] = user["username"]

        response = await client.post("/register", json=other_user)

        assert response.status_code == 409


@pytest.mark.asyncio
async def test_register_with_wrong_data_returns_422(event_loop):
    async with make_client() as client:
        wrong_values = [
            ["email", "not-an-email"],
            ["password", "123"],
            ["username", "ab"],
            ["username", "bad name!"],
            ["name", ""],
        ]
        for field, value in wrong_values:
            user_data = make_user_data()
            user_data[field] = value

            response = await client.post("/register", json=user_data)

            assert response.status_code == 422


@pytest.mark.asyncio
async def test_login_with_wrong_password_returns_401(event_loop):
    async with make_client() as client:
        user = await register_user(client)

        response = await client.post("/login", json={"username": user["username"], "password": "wrong"})

        assert response.status_code == 401


@pytest.mark.asyncio
async def test_login_unknown_user_returns_401(event_loop):
    async with make_client() as client:
        response = await client.post("/login", json={"username": "nobody_here", "password": "testpass"})

        assert response.status_code == 401


@pytest.mark.asyncio
async def test_profile_without_token_returns_401(event_loop):
    async with make_client() as client:
        response_without_token = await client.get("/profile")
        response_with_fake_token = await client.get("/profile", headers=auth_header("fake-token"))

        assert response_without_token.status_code == 401
        assert response_with_fake_token.status_code == 401


@pytest.mark.asyncio
async def test_update_profile_with_wrong_email_returns_422(event_loop):
    async with make_client() as client:
        user = await register_user(client)

        response = await client.put("/profile", headers=auth_header(user["token"]), json={"email": "broken", "name": "X"})

        assert response.status_code == 422


@pytest.mark.asyncio
async def test_password_is_not_shown_in_profile(event_loop):
    async with make_client() as client:
        user = await register_user(client)

        response = await client.get("/profile", headers=auth_header(user["token"]))

        assert "password" not in response.text
        assert user["password"] not in response.text


@pytest.mark.asyncio
async def test_user_sees_only_own_profile(event_loop):
    async with make_client() as client:
        first_user = await register_user(client)
        second_user = await register_user(client)

        response = await client.get("/profile", headers=auth_header(second_user["token"]))

        assert response.json()["username"] == second_user["username"]
        assert response.json()["username"] != first_user["username"]


@pytest.mark.asyncio
async def test_register_same_email_twice_returns_409(event_loop):
    async with make_client() as client:
        user = await register_user(client)
        other_user = make_user_data()
        other_user["email"] = user["email"]

        response = await client.post("/register", json=other_user)

        assert response.status_code == 409
