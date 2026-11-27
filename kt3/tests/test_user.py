import random
import time

from api.base_request import BaseRequest

BASE_URL = "https://petstore.swagger.io/v2"

api = BaseRequest(BASE_URL)


def make_user():
    number = random.randint(100000, 999999)
    user = {
        "id": number,
        "username": "kt3_user_" + str(number),
        "firstName": "Ivan",
        "lastName": "Testov",
        "email": "kt3_user_" + str(number) + "@example.com",
        "password": "secret123",
        "phone": "+79990000000",
        "userStatus": 1,
    }
    return user


def test_create_user():
    user = make_user()

    response = api.post("user", user)

    assert response.status_code == 200
    assert response.json()["message"] == str(user["id"])

    api.delete("user/" + user["username"])


def test_get_user():
    user = make_user()
    api.post("user", user)

    response = api.get_until_status("user/" + user["username"], 200)

    assert response.status_code == 200
    assert response.json()["username"] == user["username"]
    assert response.json()["email"] == user["email"]

    api.delete("user/" + user["username"])


def test_update_user():
    user = make_user()
    api.post("user", user)
    api.get_until_status("user/" + user["username"], 200)

    user["firstName"] = "Petr"
    response = api.put("user/" + user["username"], user)
    assert response.status_code == 200

    first_name = ""
    for attempt in range(10):
        first_name = api.get("user/" + user["username"]).json().get("firstName")
        if first_name == "Petr":
            break
        time.sleep(1)
    assert first_name == "Petr"

    api.delete("user/" + user["username"])


def test_delete_user():
    user = make_user()
    api.post("user", user)
    api.get_until_status("user/" + user["username"], 200)

    response = api.delete("user/" + user["username"])
    assert response.status_code == 200

    response = api.get_until_status("user/" + user["username"], 404)
    assert response.status_code == 404


def test_get_unknown_user_returns_404():
    response = api.get("user/kt3_no_such_user_404")

    assert response.status_code == 404
    assert response.json()["message"] == "User not found"
