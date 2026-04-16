from fastapi import FastAPI
import databases
import uvicorn


app = FastAPI()

DATABASE_URL = 'sqlite:///test.db'
database = databases.Database(DATABASE_URL)

@app.on_event("startup")
async def startup():
    await database.connect()

@app.on_event("shutdown")
async def shutdown():
    await database.disconnect()

@app.get("/users")
async def get_users():
    query = "SELECT * FROM users"
    result = await database.fetch_all(query)
    return {"users":result}


if __name__ =="__main__":
    uvicorn.run(app,host="127.0.0.1",port=8000)






