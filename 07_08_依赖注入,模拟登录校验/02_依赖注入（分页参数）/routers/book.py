from fastapi import APIRouter,HTTPException,Depends,Query


router = APIRouter(prefix="/book",tags=["book"])  #依然是规定在book路径下

def pagination_params(           # depands所需的公共函数
        page : int = Query(1,ge=1),
        page_size : int = Query(10,ge=1,le=100)
):          #两个查询参数，等等要返回的
    return{
        "page":page,
        "page_size":page_size
    }
# 这个pagination_params是给depends用的函数，我能不能理解为python里面封装成函数的作用


@router.get("/search")
def get_book_list(
        keyword:str = Query(...),
        params: dict = Depends(pagination_params)
):
                    #调用了depends依赖注入，把返回值给params
    return{
        "code":200,
        "message":"success",
        "data":{
            "page":params["page"],   #params["page"]是什么意思？["page"]是什么作用？把params里面的page拉出来吗？但是为什么又有""
            "page_size":params["page_size"],
            "list":[
                {"id":1,"title":"FAstAPI入门"},
                {"id":2,"title":"Python基础"}
            ]

        }
    }


