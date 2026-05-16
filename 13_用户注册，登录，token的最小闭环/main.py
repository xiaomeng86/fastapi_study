from contextlib import asynccontextmanager
from fastapi import FastAPI
import uvicorn

from routers import book
from routers import user
from database import create_tables    #  create_tables不是函数吗，调用过来干什么
from pydantic import BaseModel,Field

@asynccontextmanager
async def lifespan(app:FastAPI):  #这里的app是不是下文定义的app
    await create_tables()
    yield

app = FastAPI(lifespan=lifespan)# lifespan=lifespan是啥意思

app.include_router(book.router)  #这两句啥意思，我记得之前学过，但是我忘了
app.include_router(user.router)

if __name__ == '__main__':
    uvicorn.run(app,host='127.0.0.1',port=8000)


