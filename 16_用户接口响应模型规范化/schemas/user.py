from pydantic import BaseModel, Field

class UserRegister(BaseModel):
    username: str = Field(..., min_length=1,max_length=50)
    password: str = Field(..., min_length=1,max_length=50)
    nickname: str = Field(..., min_length=1,max_length=50)

class UserLogin(BaseModel):
    username: str = Field(..., min_length=1,max_length=50)
    password: str = Field(..., min_length=1,max_length=50)

class UserInfoOut(BaseModel):
    id:int
    username: str
    password: str
    token: str | None=None

    model_config={
        "from_attributes":True
    }


class UserRegisterOut(BaseModel):
    id: int
    username: str
    password: str

    model_config = {
        "from_attributes": True
    }

class UserLoginData(BaseModel):
    token: str
    user: UserInfoOut

class UserResponse(BaseModel):
    code: int
    message: str
    data: UserRegisterOut

class UserRegisterResponse(BaseModel):
    code: int
    message: str
    data: UserRegisterOut

class UserLoginResponse(BaseModel):
    code: int
    message: str
    data: UserLoginData


