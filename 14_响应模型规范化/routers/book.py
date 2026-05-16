from fastapi import APIRouter,HTTPException,Depends,Query,HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select


from models.book import Book


from database import get_db

from pydantic import BaseModel,Field
class BookCreate(BaseModel):
    title: str = Field(...,min_length=1,max_length=100)
    author: str = Field(...,min_length=1,max_length=100)
    price: int = Field(...,ge=0)
    publisher: str = Field(...,min_length=1,max_length=100)

class BookOut(BaseModel):
    id: int
    title: str
    author: str
    price: int
    publisher: str

    model_config={
        "from_attributes":True
    }

router = APIRouter(prefix="/book",tags=["book"])


@router.get("/db-test")
async def db_test(db: AsyncSession = Depends(get_db)):
    return{
        "code":200,
        "message":"success",
        "data": "成功拿到数据库session"
    }

@router.post("/orm-add")
async def add_book(data: BookCreate , db:AsyncSession = Depends(get_db)):
    book = Book(
        title=data.title,
        author=data.author,
        price=data.price,
        publisher=data.publisher
    )
    db.add(book)
    await db.flush()

    book_data=BookOut.model_validate(book)
    return{
        "code":200,
        "message":"success",
        "data":book_data
    }

@router.get("/orm-list")
async def get_book_list(db: AsyncSession = Depends(get_db)):
    stmt = select(Book)
    result = await db.execute(stmt)  #这里是怎么拿到db的？在当前文件我还没看到有用到depends依赖注入的啊。这里的execute又有什么作用
    books = result.scalars().all() #取出orm对象又是什么意思，什么叫orm对象

    books_data=[BookOut.model_validate(book) for book in books]
    return {
        "code":200,
        "message":"success",
        "data":books_data
    }

@router.get("/orm/{book_id}")
async def get_book_by_id(book_id: int, db: AsyncSession = Depends(get_db)):
    stmt = select(Book).where(Book.id == book_id)
    result = await db.execute(stmt)
    book = result.scalar_one_or_none()

    if book is None:
        raise HTTPException(status_code=404, detail="书籍不存在")

    book_data= BookOut.model_validate(book)
    return {
        "code":200,
        "message":"success",
        "data":book_data
    }

@router.put("/orm/{book_id}")
async def update_book(
        book_id: int,
        data: BookCreate,
        db: AsyncSession = Depends(get_db)
):
    stmt = select(Book).where(Book.id == book_id)
    result = await db.excute(stmt)
    book = result.scalar_one_or_none()

    if book is None:
        raise HTTPException(status_code=404, detail="书籍不存在")

    book.title = data.title
    book.author = data.author
    book.price = data.price
    book.publisher = data.publisher

    return{
        "code":200,
        "message":"success",
        "data":{
            "id":book.id,
            "title":book.title,
            "author":book.author,
            "price":book.price,
            "publisher":book.publisher
        }
    }


@router.delete("/orm/{book_id}")
async def delete_book(book_id, db: AsyncSession = Depends(get_db)):
    stmt = select(Book).where(Book.id == book_id)
    result = await db.execute(stmt)
    book = result.scalar_one_or_none()

    if book is None:
        raise HTTPException(status_code=404,detail="书籍不存在")

    await db.delete(book)

    return{
        "code":200,
        "message":"success",
        "data":f"id为{book_id}的书籍已删除"
    }
