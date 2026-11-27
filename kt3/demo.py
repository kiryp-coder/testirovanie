from api.base_request import BaseRequest

BASE_URL = "https://petstore.swagger.io/v2"

api = BaseRequest(BASE_URL)

user = {
    "id": 424242,
    "username": "kt3_demo_user",
    "firstName": "Demo",
    "lastName": "User",
    "email": "kt3_demo_user@example.com",
    "password": "secret123",
    "phone": "+70000000000",
    "userStatus": 1,
}

print("===== USER: 4 запроса =====")
api.post("user", user)
api.get_until_status("user/kt3_demo_user", 200)
user["firstName"] = "Changed"
api.put("user/kt3_demo_user", user)
api.delete("user/kt3_demo_user")

order = {
    "id": 424242,
    "petId": 7,
    "quantity": 1,
    "status": "placed",
    "complete": False,
}

print("===== STORE: 4 запроса =====")
api.post("store/order", order)
api.get_until_status("store/order/424242", 200)
api.get("store/inventory")
api.delete("store/order/424242")
