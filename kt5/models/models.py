import random

from pydantic import BaseModel


class User(BaseModel):
    id: int
    username: str
    firstName: str
    lastName: str
    email: str
    password: str
    phone: str
    userStatus: int


class Order(BaseModel):
    id: int
    petId: int
    quantity: int
    shipDate: str
    status: str
    complete: bool


class ApiResponse(BaseModel):
    code: int
    type: str
    message: str


def make_user():
    number = random.randint(100000, 999999)
    user = User(
        id=number,
        username="kt5_user_" + str(number),
        firstName="Ivan",
        lastName="Testov",
        email="kt5_user_" + str(number) + "@example.com",
        password="secret123",
        phone="+79990000000",
        userStatus=1,
    )
    return user


def make_order():
    order = Order(
        id=random.randint(100000, 999999),
        petId=7,
        quantity=2,
        shipDate="2026-11-20T10:00:00.000+0000",
        status="placed",
        complete=False,
    )
    return order
