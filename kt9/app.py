import hashlib
import secrets

from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel, EmailStr, Field

app = FastAPI(title="Profile service")

users = {}
tokens = {}


class RegisterData(BaseModel):
    username: str = Field(min_length=3, max_length=30, pattern="^[A-Za-z0-9_]+$")
    password: str = Field(min_length=6)
    email: EmailStr
    name: str = Field(min_length=1)


class LoginData(BaseModel):
    username: str
    password: str


class ProfileData(BaseModel):
    email: EmailStr
    name: str = Field(min_length=1)


def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


def create_token(username):
    token = secrets.token_hex(16)
    tokens[token] = username
    return token


def get_username_by_token(authorization):
    token = authorization.replace("Bearer ", "")
    if token not in tokens:
        raise HTTPException(status_code=401, detail="Нужен действительный токен")
    return tokens[token]


def make_profile(username):
    user = users[username]
    profile = {
        "username": username,
        "email": user["email"],
        "name": user["name"],
    }
    return profile


@app.post("/api/register", status_code=201)
async def register(data: RegisterData):
    if data.username in users:
        raise HTTPException(status_code=409, detail="Пользователь уже существует")

    users[data.username] = {
        "password_hash": hash_password(data.password),
        "email": data.email,
        "name": data.name,
    }
    token = create_token(data.username)
    return {"access_token": token}


@app.post("/api/login")
async def login(data: LoginData):
    if data.username not in users:
        raise HTTPException(status_code=401, detail="Неверное имя пользователя или пароль")

    user = users[data.username]
    if user["password_hash"] != hash_password(data.password):
        raise HTTPException(status_code=401, detail="Неверное имя пользователя или пароль")

    token = create_token(data.username)
    return {"access_token": token}


@app.get("/api/profile")
async def get_profile(authorization: str = Header(default="")):
    username = get_username_by_token(authorization)
    return make_profile(username)


@app.put("/api/profile")
async def update_profile(data: ProfileData, authorization: str = Header(default="")):
    username = get_username_by_token(authorization)
    users[username]["email"] = data.email
    users[username]["name"] = data.name
    return make_profile(username)
