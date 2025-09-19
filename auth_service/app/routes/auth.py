from fastapi import APIRouter, Depends, Form
from sqlalchemy.orm import Session
from app.schemas.user import UserCreate, UserLogin
from app.services.auth_service import register_user, login_user
from app.utils.db import get_db

router = APIRouter()

# ✅ Регистрация пользователя
@router.post("/auth/register")
def register(user: UserCreate, db: Session = Depends(get_db)):
    return register_user(user, db)

# 🔐 Логин через JSON
@router.post("/auth/login-json")
def login_json(user: UserLogin, db: Session = Depends(get_db)):
    return login_user(user, db)

# 🔐 Логин через форму (x-www-form-urlencoded)
@router.post("/auth/login-form")
def login_form(
    username: str = Form(...),
    password: str = Form(...),
    db: Session = Depends(get_db)
):
    user = UserLogin(email=username, password=password)
    return login_user(user, db)