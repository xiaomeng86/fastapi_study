import uuid
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

from fastapi import APIRouter, Depends, HTTPException, Query,Header
from pydantic import BaseModel, Field
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from database import get_db
from models.user import User

from pwdlib import PasswordHash
from schemas.user import (
    UserRegister,
    UserLogin,
    UserInfoOut,
    UserRegisterOut,
    UserLoginData,
    UserResponse,
    UserRegisterResponse,
    UserLoginResponse,
)

security = HTTPBearer()

router = APIRouter(prefix="/user", tags=["user"])

password_hash=PasswordHash.recommended()

def get_password_hash(password: str) -> str:
    return password_hash.hash(password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return password_hash.verify(plain_password, hashed_password)


def make_token() -> str:
    return str(uuid.uuid4())


async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: AsyncSession = Depends(get_db)
):
    token=credentials.credentials

    stmt = select(User).where(User.token == token)
    result = await db.execute(stmt)
    user = result.scalar_one_or_none()

    if user is None:
        raise HTTPException(status_code=401, detail="未登录或 token 错误")

    return user


@router.post("/register")
async def register_user(data: UserRegister, db: AsyncSession = Depends(get_db)):
    stmt = select(User).where(User.username == data.username)
    result = await db.execute(stmt)
    existing_user = result.scalar_one_or_none()

    if existing_user is not None:
        raise HTTPException(status_code=400, detail="用户名已存在")

    user = User(
        username=data.username,
        password=get_password_hash(data.password),
        nickname=data.nickname,
        token=None
    )

    db.add(user)
    await db.flush()

    user_data = UserRegisterOut.model_validate(user)
    return {
        "code": 200,
        "message": "注册成功",
        "data": user_data
    }


@router.post("/login")
async def login_user(data: UserLogin, db: AsyncSession = Depends(get_db)):
    stmt = select(User).where(User.username == data.username)
    result = await db.execute(stmt)
    user = result.scalar_one_or_none()

    if user is None:
        raise HTTPException(status_code=400, detail="用户名不存在")

    if not verify_password(data.password,user.password):
        raise HTTPException(status_code=400, detail="密码错误")

    user.token = make_token()

    user_data = UserInfoOut.model_validate(user)
    return {
        "code": 200,
        "message": "登录成功",
        "data": {
            "token": user.token,
            "user": user_data
        }
    }


@router.get("/info",response_model=UserResponse)
async def get_user_info(current_user: User = Depends(get_current_user)):
    user_data = UserInfoOut.model_validate(current_user)
    return {
        "code": 200,
        "message": "success",
        "data": user_data
    }