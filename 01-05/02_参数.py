from fastapi import FastAPI,Path,Query  #导包，FastAPi，Path，Query
import uvicorn

app = FastAPI()        # 创造Fastapi类的app对象，所有的路由都在这里进入

@app.get("/user/{user_id}")      #路径参数
def get_user(user_id : int = Path(...,gt=0,lt=5),):   #输入数字，大于0，小于5
    return {"user_id":user_id}        # 返回值

@app.get("/user_age/age")       #查询参数
def get_age(age : int = Query(..., ge=18)):        #输入大于18的参数
    return {"age":age}          # 返回值

if __name__ =="__main__":
    uvicorn.run(app,host="127.0.0.1",port=8000)


