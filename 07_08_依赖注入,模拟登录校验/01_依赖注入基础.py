from fastapi import FastAPI,Depends
import uvicorn

app = FastAPI()

def get_common_msg():
    return "这是公共逻辑返回的数据"

@app.get("/test")
async def test(msg:str = Depends(get_common_msg)):
           # 所以其实参数是msg？，那msg：str是什么意思？表达str就是msg的意思吗
    return {
        "code":200,
        "message":"success",
        "data":msg
    }

if __name__ =="__main__":
    uvicorn.run(app,host="127.0.0.1",port=8000)









