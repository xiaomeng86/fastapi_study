from fastapi import APIRouter,HTTPException

router = APIRouter(prefix="/book",tags=["book"])     #APIRouter是什么，类似与FastAPI()的一大类吗？所以routers就是类似于app的一个小对象，一个小路由？
                                                #规定prefix是不是给这个路由规定路径/book？
@router.get("/{book_id}")            #这个语法糖还是@路由.行为("")的格式是吗？只是因为在这个文件下的路由是routers，所以路由名相较之前发生变化？
def get_book(book_id : int):
    if book_id != 1:
        raise HTTPException(status_code=404,detail="书籍不存在")

    return{
        "code":200,             #return下面的内容其实是不是随便写的
        "message":"success",
        "data":{
            "book_id":1,
            "title":"fastapi入门"
        }
    }


