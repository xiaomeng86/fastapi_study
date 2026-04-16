import uvicorn
from fastapi import FastAPI  #导包

app=FastAPI()   # 创建app对象，是来自FastAPI 类的

@app.get("/")        #app这个对象用get函数得到的路径？
def home():     #定义函数
    return {"mes":"首页"}    #调用函数以后的返回的东西


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1",port=8000)

