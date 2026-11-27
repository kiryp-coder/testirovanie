import time

import allure

from api.base_request import BaseRequest
from models.models import ApiResponse, User, make_user

BASE_URL = "https://petstore.swagger.io/v2"

api = BaseRequest(BASE_URL)


@allure.feature("User")
@allure.title("Создание пользователя")
def test_create_user():
    user = make_user()

    response = api.post("user", user.model_dump())

    assert response.status_code == 200
    answer = ApiResponse.model_validate(response.json())
    assert answer.message == str(user.id)

    api.delete("user/" + user.username)


@allure.feature("User")
@allure.title("Получение пользователя по имени")
def test_get_user():
    user = make_user()
    api.post("user", user.model_dump())

    response = api.get_until_status("user/" + user.username, 200)

    assert response.status_code == 200
    received_user = User.model_validate(response.json())
    assert received_user.username == user.username
    assert received_user.email == user.email

    api.delete("user/" + user.username)


@allure.feature("User")
@allure.title("Изменение имени пользователя")
def test_update_user():
    user = make_user()
    api.post("user", user.model_dump())
    api.get_until_status("user/" + user.username, 200)

    user.firstName = "Petr"
    response = api.put("user/" + user.username, user.model_dump())
    assert response.status_code == 200

    first_name = ""
    for attempt in range(10):
        received_user = User.model_validate(api.get("user/" + user.username).json())
        first_name = received_user.firstName
        if first_name == "Petr":
            break
        time.sleep(1)
    assert first_name == "Petr"

    api.delete("user/" + user.username)


@allure.feature("User")
@allure.title("Удаление пользователя")
def test_delete_user():
    user = make_user()
    api.post("user", user.model_dump())
    api.get_until_status("user/" + user.username, 200)

    response = api.delete("user/" + user.username)
    assert response.status_code == 200

    response = api.get_until_status("user/" + user.username, 404)
    assert response.status_code == 404


@allure.feature("User")
@allure.title("Несуществующий пользователь — 404")
def test_get_unknown_user_returns_404():
    response = api.get("user/kt5_no_such_user_404")

    assert response.status_code == 404
    answer = ApiResponse.model_validate(response.json())
    assert answer.message == "User not found"
