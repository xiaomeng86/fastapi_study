from fastapi import FastAPI,Path,Query
from pydantic import BaseModel,Field
import uvicorn                     #导包

app = FastAPI()              #创建app对象
class User(BaseModel):        #创造pydantic的User子类
    username: str = Field(...,min_length=1,max_length=20,description="最小要一位")   #User子类的属性，即做出要求跟拘束
    password: str = Field(...,min_length=2,max_length=20)
    email: str

@app.post("/register")              #post请求，调用下面的register函数
def register(user: User):
    return {f"username":{user.username},"email":user.email}   #最终返回结果

if __name__ =="__main__":
    uvicorn.run(app,host="127.0.0.1",port=8000)



