from fastapi import FastAPI,HTTPException
import uvicorn
app = FastAPI()
@app.get("/book/{book_id}")
async def get_book(book_id:int):
    if book_id != 1:
        raise HTTPException(status_code = 404,detail="用户不存在")

    return {          # 输入不是1的数，确实是返回用户不存在。但是输出1，会提示Internal Server Error
        "code":200,
        "message":"success",
        "data":...
    }

if __name__ =="__main__":
    uvicorn.run(app,host="127.0.0.1",port=8000)







