from fastapi import FastAPI
import uvicorn
from routers import book #这里的routers是挂载app路由下的一个小路由吗
                               #import book是不是就是从book.py拉取的过程
from routers import user
app = FastAPI()

app.include_router(book.router)  #在这一步实现小路由挂载到app路由下
app.include_router(user.router)


if __name__ =="__main__":
    uvicorn.run(app,host="127.0.0.1",port=8000)

