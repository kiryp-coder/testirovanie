import allure

from api.base_request import BaseRequest
from models.models import Order, make_order

BASE_URL = "https://petstore.swagger.io/v2"

api = BaseRequest(BASE_URL)


@allure.feature("Store")
@allure.title("Оформление заказа")
def test_place_order():
    order = make_order()

    response = api.post("store/order", order.model_dump())

    assert response.status_code == 200
    received_order = Order.model_validate(response.json())
    assert received_order.id == order.id
    assert received_order.quantity == 2
    assert received_order.status == "placed"

    api.delete("store/order/" + str(order.id))


@allure.feature("Store")
@allure.title("Получение заказа по id")
def test_get_order():
    order = make_order()
    api.post("store/order", order.model_dump())

    response = api.get_until_status("store/order/" + str(order.id), 200)

    assert response.status_code == 200
    received_order = Order.model_validate(response.json())
    assert received_order.id == order.id
    assert received_order.complete == False

    api.delete("store/order/" + str(order.id))


@allure.feature("Store")
@allure.title("Удаление заказа")
def test_delete_order():
    order = make_order()
    api.post("store/order", order.model_dump())
    api.get_until_status("store/order/" + str(order.id), 200)

    response = api.delete("store/order/" + str(order.id))
    assert response.status_code == 200

    response = api.get_until_status("store/order/" + str(order.id), 404)
    assert response.status_code == 404


@allure.feature("Store")
@allure.title("Остатки магазина")
def test_get_inventory():
    response = api.get("store/inventory")

    assert response.status_code == 200
    assert type(response.json()) == dict


@allure.feature("Store")
@allure.title("Нечисловой id заказа — 404")
def test_get_order_with_wrong_id_returns_404():
    response = api.get("store/order/abc")

    assert response.status_code == 404
