import allure
import pytest
from pydantic import ValidationError

from models.models import Order, User, make_order, make_user


@allure.feature("Модели Pydantic")
@allure.title("Из модели получается JSON со всеми полями")
def test_user_model_makes_json():
    user = make_user()

    user_json = user.model_dump()

    assert user_json["username"] == user.username
    assert user_json["firstName"] == "Ivan"
    assert len(user_json) == 8


@allure.feature("Модели Pydantic")
@allure.title("Каждый новый пользователь получает своё имя")
def test_users_are_different():
    first_user = make_user()
    second_user = make_user()

    assert first_user.username != second_user.username


@allure.feature("Модели Pydantic")
@allure.title("Правильный JSON проходит проверку")
def test_correct_json_is_accepted():
    order_json = make_order().model_dump()

    order = Order.model_validate(order_json)

    assert order.quantity == 2


@allure.feature("Модели Pydantic")
@allure.title("JSON без обязательного поля не проходит проверку")
def test_json_without_field_is_rejected():
    user_json = make_user().model_dump()
    del user_json["email"]

    with pytest.raises(ValidationError):
        User.model_validate(user_json)


@allure.feature("Модели Pydantic")
@allure.title("JSON с текстом вместо числа не проходит проверку")
def test_json_with_wrong_type_is_rejected():
    order_json = make_order().model_dump()
    order_json["quantity"] = "много"

    with pytest.raises(ValidationError):
        Order.model_validate(order_json)
