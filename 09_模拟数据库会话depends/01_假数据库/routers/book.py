from fastapi import APIRouter,HTTPException,Depends,Query,HTTPException


router = APIRouter(prefix="/book",tags=["book"])

fake_books = [
    {"id": 1, "title": "FastAPI 入门", "author": "张三"},
    {"id": 2, "title": "Python 基础", "author": "李四"},
    {"id": 3, "title": "数据库入门", "author": "王五"}
]
def get_db():
    return fake_books

@router.get("/list")
def get_book_list(db: list = Depends(get_db)):
    return{
        "code":200,
        "message":"success",
        "data":db       #只获取list？那是获取数据库里面的id？还是所有东西
    }

@router.get("/search")
def get_book_search(
        keyword: str = Query(...),  #其实...我不懂是什么，是等着我在网址那里输入吗
        db: list =Depends(get_db)
):

    result=[]       #一个空列表存储后续找到的书的title

    for book in db:
        if keyword in book["title"]:  #我只是搜索FastAPI，他也给我返回了FastAPI入门。
            result.append(book)
    return {
        "code":200,
        "message":"success",
        "data":{
            "keyword":keyword,
            "list":result
        }
    }

@router.get("/{book_id}")
def get_book_id(
        book_id : int,
        db : list = Depends(get_db)
):
    for book in db:
        if book["id"]==book_id:
            return{
                "code":200,
                "message":"success",
                "data":book
            }
    raise HTTPException(status_code=404,detail="书籍不存在")