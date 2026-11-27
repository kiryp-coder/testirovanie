import random

from api.base_request import BaseRequest

BASE_URL = "https://petstore.swagger.io/v2"

api = BaseRequest(BASE_URL)


def make_order():
    order = {
        "id": random.randint(100000, 999999),
        "petId": 7,
        "quantity": 2,
        "shipDate": "2026-11-20T10:00:00.000Z",
        "status": "placed",
        "complete": False,
    }
    return order


def test_place_order():
    order = make_order()

    response = api.post("store/order", order)

    assert response.status_code == 200
    assert response.json()["id"] == order["id"]
    assert response.json()["quantity"] == 2
    assert response.json()["status"] == "placed"

    api.delete("store/order/" + str(order["id"]))


def test_get_order():
    order = make_order()
    api.post("store/order", order)

    response = api.get_until_status("store/order/" + str(order["id"]), 200)

    assert response.status_code == 200
    assert response.json()["id"] == order["id"]
    assert response.json()["complete"] == False

    api.delete("store/order/" + str(order["id"]))


def test_delete_order():
    order = make_order()
    api.post("store/order", order)
    api.get_until_status("store/order/" + str(order["id"]), 200)

    response = api.delete("store/order/" + str(order["id"]))
    assert response.status_code == 200

    response = api.get_until_status("store/order/" + str(order["id"]), 404)
    assert response.status_code == 404


def test_get_inventory():
    response = api.get("store/inventory")

    assert response.status_code == 200
    assert type(response.json()) == dict


def test_get_order_with_wrong_id_returns_404():
    response = api.get("store/order/abc")

    assert response.status_code == 404
