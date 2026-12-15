from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

import database.db_service as db_service

app = FastAPI()

# Даём разрешение от кого принимать запросы
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # принимаемые адреса
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class AuthValidator(BaseModel):
    username : str = Field(min_length = 3, max_length = 12)
    password : str = Field(min_length = 6, max_length = 24)


# -----Запросы для login.html-----

# Принимает запросы на регистрацию
# принимает json строку с username и password
# отдаёт user_id, username.

@app.post("/register")
def register(data: AuthValidator):
    user = db_service.add_user(data.username, data.password)

    # user - возвращает none, если пользователь уже создан
    if user is None:
        raise HTTPException(status_code=400,
                            detail="Неверное имя пользователя или пароль")
    
    return {"user_id": user.id,
             "username": user.username}


# Принимает запросы на логин
# принимает json строку с username, password
# отдаёт user_id, username

@app.post("/login")
def login(data: AuthValidator):
    user = db_service.get_user(data.username, data.password)
    # user возвращает None, если не найден
    if user is None:
        raise HTTPException(status_code=400,
                            detail="Неверное имя пользователя или пароль")
    return {"user_id": user.id, "username": user.username}

