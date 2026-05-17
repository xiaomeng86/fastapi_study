import uuid

from fastapi import APIRouter, Depends, HTTPException, Query
from pydantic import BaseModel, Field
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from database import get_db
from models.user import User

from pwdlib import PasswordHash


router = APIRouter(prefix="/user", tags=["user"])

password_hash=PasswordHash.recommended()

def get_password_hash(password: str) -> str:
    return password_hash.hash(password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return password_hash.verify(plain_password, hashed_password)

class UserRegister(BaseModel):
    username: str = Field(..., min_length=1, max_length=50)
    password: str = Field(..., min_length=1, max_length=50)
    nickname: str = Field(..., min_length=1, max_length=50)


class UserLogin(BaseModel):
    username: str = Field(..., min_length=1, max_length=50)
    password: str = Field(..., min_length=1, max_length=50)


def make_token() -> str:
    return str(uuid.uuid4())


async def get_current_user(
    token: str = Query(..., description="登录后拿到的 token"),
    db: AsyncSession = Depends(get_db)
):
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

    return {
        "code": 200,
        "message": "注册成功",
        "data": {
            "id": user.id,
            "username": user.username,
            "nickname": user.nickname
        }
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

    return {
        "code": 200,
        "message": "登录成功",
        "data": {
            "token": user.token,
            "user": {
                "id": user.id,
                "username": user.username,
                "nickname": user.nickname
            }
        }
    }


@router.get("/info")
async def get_user_info(current_user: User = Depends(get_current_user)):
    return {
        "code": 200,
        "message": "success",
        "data": {
            "id": current_user.id,
            "username": current_user.username,
            "nickname": current_user.nickname,
            "token": current_user.token
        }
    }