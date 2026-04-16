from fastapi import APIRouter,Depends,Query,HTTPException

router = APIRouter(prefix="/user",tags=["user"])

def get_current_user(token: str = Query(...,description="用户登录token")):
    if token != "abc123":
        raise HTTPException(status_code=401,detail="未登录成功")

    return {
        "id":1,
        "username":"tom",
        "nickname":"汤姆"
    }

@router.get("/info")
def get_user_info(current_user: dict = Depends(get_current_user)):
    return{
        "code":200,
        "message":"success",
        "data":current_user
    }

@router.get("/history")
def get_user_history(current_user: dict = Depends(get_current_user)):
    return{
        "code":200,
        "message":"success",
        "data":{
            "user":current_user,
            "history":[
                {"id":1},
                {"id":2}
            ]
        }
    }

















