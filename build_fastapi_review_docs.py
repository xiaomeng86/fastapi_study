from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor


ROOT = Path(__file__).resolve().parent


STAGES = [
    {
        "folder": "01-05",
        "filename": "01-05_FastAPI基础复习知识点.docx",
        "title": "01-05 FastAPI 基础复习知识点",
        "position": "单文件 FastAPI 入门阶段。目标是理解一个请求如何进入路由函数，以及参数、请求体、响应、异常的基本形态。",
        "map": [
            "创建 app = FastAPI()，让项目有一个 Web 应用入口。",
            "用 @app.get / @app.post 把 URL 和 Python 函数绑定起来。",
            "用 Path、Query、Field 做入参校验。",
            "用 Pydantic BaseModel 接收 JSON 请求体。",
            "用 HTTPException 主动返回错误响应。",
        ],
        "files": [
            ("01_路由.py", "启动层 + 路由层", "第一个 FastAPI 程序：创建 app、定义首页路由、用 uvicorn 启动。"),
            ("02_参数.py", "参数层", "路径参数 user_id 和查询参数 age，配合 Path / Query 做约束。"),
            ("03_请求体参数.py", "Schema 入门", "用 Pydantic BaseModel 定义请求体结构，用 Field 约束字段。"),
            ("04_异步编程.py", "异步连接入门", "用 async/await、startup/shutdown 管理数据库连接生命周期。"),
            ("05_响应与错误处理.py", "响应与异常", "用 HTTPException 返回 404，用字典模拟统一响应格式。"),
        ],
        "knowledge": [
            "FastAPI 应用对象是路由注册的中心，所有 @app.get/@app.post 都挂在 app 上。",
            "路径参数来自 URL 路径本身，例如 /user/1；查询参数来自 ?age=18。",
            "Path、Query、Field 的核心作用不是取值，而是声明校验规则和接口文档信息。",
            "Pydantic 模型负责把请求 JSON 转成 Python 对象，同时做字段校验。",
            "HTTPException 是主动中断正常流程并返回指定 HTTP 错误的工具。",
            "async def 配合 await 用来等待 I/O，例如数据库查询、网络请求。",
        ],
        "master": [
            "能说清楚路径参数、查询参数、请求体参数分别从哪里来。",
            "能理解为什么函数参数写了 int，FastAPI 就会尝试转换并校验。",
            "能区分 return 普通字典和 raise HTTPException 的执行结果。",
            "能理解启动事件和关闭事件为什么适合管理连接资源。",
        ],
        "pitfalls": [
            "把 code: 200 当成真正的 HTTP 状态码。它只是响应体里的普通字段。",
            "认为 Field/Query/Path 是在函数内部执行的普通判断。它们更多是声明给 FastAPI 的校验规则。",
            "看到 async 就以为一定更快。真正有意义的是里面有可 await 的 I/O 操作。",
            "用 Ellipsis (...) 当作真实响应数据。它常用于表示必填，但不适合作为接口返回数据。",
        ],
        "issues": [
            ("P0", "05_响应与错误处理.py 的 data: ... 可能导致响应序列化异常，应改成真实数据或 None。"),
            ("P1", "统一响应格式已经有雏形，但还没有抽成公共函数或 response_model。当前学习阶段可以接受。"),
            ("P2", "后续可补 response_model、统一异常处理、接口文档字段说明。"),
        ],
        "questions": [
            "为什么 /user/{user_id} 里的 user_id 会自动传给函数参数 user_id？",
            "Path(..., gt=0) 里面的 ... 表示什么？",
            "查询参数和请求体参数在 HTTP 请求中的位置有什么区别？",
            "raise HTTPException 后，后面的 return 还会执行吗？",
            "async def 里什么时候必须写 await？",
        ],
    },
    {
        "folder": "06_项目结构与模块化路由",
        "filename": "06_项目结构与模块化路由_复习知识点.docx",
        "title": "06 项目结构与模块化路由复习知识点",
        "position": "从单文件进入项目拆分阶段。目标是理解 main.py 不再写所有接口，而是把业务路由拆到 routers 目录。",
        "map": [
            "main.py 创建 FastAPI 主应用。",
            "routers/book.py 创建一个 APIRouter 小路由对象。",
            "main.py 通过 include_router 把小路由挂载到主应用。",
            "prefix='/book' 统一给该模块下的接口加路径前缀。",
        ],
        "files": [
            ("main.py", "启动层", "创建 app，导入 book 路由，并 include_router 挂载。"),
            ("routers/book.py", "路由层", "定义 /book/{book_id} 接口，模拟查询书籍详情。"),
            ("routers/user.py", "预留路由文件", "当前为空，代表后续可以扩展用户模块。"),
        ],
        "knowledge": [
            "APIRouter 可以理解为一个小型路由收纳盒，用来按业务模块整理接口。",
            "include_router 的作用是把小路由注册到主 app，否则接口不会生效。",
            "prefix 会和具体装饰器路径拼接，例如 prefix='/book' + '/{book_id}' = '/book/{book_id}'。",
            "tags 主要影响 Swagger 文档分组，不改变接口逻辑。",
            "模块化路由解决的是项目变大后 main.py 过于臃肿的问题。",
        ],
        "master": [
            "能画出 main.py -> routers.book.router -> get_book 的调用关系。",
            "能解释 APIRouter 和 FastAPI() 的相似点与区别。",
            "能判断一个接口为什么访问不到：是否没有 include_router，路径是否拼错。",
        ],
        "pitfalls": [
            "以为 import routers.book 就等于接口自动生效。真正生效还需要 include_router。",
            "把 prefix 和 @router.get 的路径看成二选一。实际上它们会拼接。",
            "认为 routers 目录有特殊魔法。它只是普通 Python 包，结构是人为约定。",
        ],
        "issues": [
            ("P0", "当前没有明显会导致主流程跑不通的问题。"),
            ("P1", "routers/user.py 为空，说明用户模块只是预留；复习时不要误以为它已经被挂载。"),
            ("P2", "后续可以把统一响应结构、Schema、CRUD 再继续拆出去。"),
        ],
        "questions": [
            "APIRouter(prefix='/book') 的 prefix 会影响最终访问路径吗？",
            "为什么 main.py 里必须写 app.include_router(book.router)？",
            "tags=['book'] 主要影响哪里？",
            "routers 目录本身是 FastAPI 要求的吗，还是项目组织习惯？",
        ],
    },
    {
        "folder": "07_08_依赖注入,模拟登录校验",
        "filename": "07_08_Depends依赖注入复习知识点.docx",
        "title": "07-08 Depends 依赖注入复习知识点",
        "position": "依赖注入入门阶段。目标是理解公共逻辑如何先执行，再把结果交给真正的路由函数。",
        "map": [
            "普通函数封装公共逻辑，例如分页参数、当前用户校验。",
            "路由参数里写 Depends(公共函数)。",
            "FastAPI 在执行路由函数前，先执行依赖函数。",
            "依赖函数的返回值会注入到路由函数参数里。",
        ],
        "files": [
            ("01_依赖注入基础.py", "依赖注入基础", "用 get_common_msg 演示 Depends 的返回值注入。"),
            ("02_依赖注入（分页参数）/main.py", "启动层", "挂载 user 和 book 两个模块化路由。"),
            ("02_依赖注入（分页参数）/routers/book.py", "路由层 + 分页依赖", "把 page/page_size 封装成 pagination_params，再注入搜索接口。"),
            ("02_依赖注入（分页参数）/routers/user.py", "路由层 + 模拟认证", "用 token 查询参数模拟当前用户校验。"),
        ],
        "knowledge": [
            "Depends 的核心不是'调用函数'，而是告诉 FastAPI：这个参数需要由某个依赖函数提供。",
            "分页参数适合抽成依赖，因为很多列表接口都会用到 page 和 page_size。",
            "登录校验适合抽成依赖，因为很多需要登录的接口都要先拿到 current_user。",
            "依赖函数也可以声明 Query 参数，FastAPI 会一起解析和校验。",
            "依赖可以层层嵌套，后面数据库 session、当前用户都会沿用这个模式。",
        ],
        "master": [
            "能解释 msg: str = Depends(get_common_msg) 中 msg 的值从哪里来。",
            "能解释 params['page'] 是从依赖函数返回的字典里取 page。",
            "能理解 get_current_user 失败时直接 raise HTTPException，真正的业务接口不会继续执行。",
        ],
        "pitfalls": [
            "把 Depends 当成普通函数返回值。它是一个声明，真正执行由 FastAPI 控制。",
            "以为依赖只能返回字符串。实际上可以返回 dict、ORM 对象、数据库 session 等。",
            "把模拟 token 当成真实登录体系。这里主要是为了理解认证链路。",
        ],
        "issues": [
            ("P0", "当前没有明显会导致学习主流程跑不通的问题。"),
            ("P1", "token 放在 Query 中只是课程阶段写法，真实项目通常放在 Header 的 Authorization。"),
            ("P1", "分页依赖返回 dict 可以学懂流程，但后续也可以用 Pydantic 模型或专门的分页对象表达。"),
            ("P2", "后续可以学习依赖复用、子依赖、全局依赖。"),
        ],
        "questions": [
            "Depends(get_current_user) 为什么能让接口先做登录校验？",
            "pagination_params 返回的 dict 最后被哪个参数接收？",
            "Query(1, ge=1) 和 Query(..., ge=1) 有什么区别？",
            "依赖函数 raise HTTPException 后，路由函数还会执行吗？",
        ],
    },
    {
        "folder": "09_模拟数据库会话depends",
        "filename": "09_模拟数据库会话Depends复习知识点.docx",
        "title": "09 模拟数据库会话 Depends 复习知识点",
        "position": "从普通依赖过渡到数据库依赖的阶段。目标是先用假数据理解 db: list = Depends(get_db) 的形状。",
        "map": [
            "fake_books 模拟数据库中的表数据。",
            "get_db 返回 fake_books，模拟获取数据库连接或会话。",
            "路由函数通过 Depends(get_db) 拿到 db。",
            "接口在 db 里做列表返回、搜索、按 id 查询。",
        ],
        "files": [
            ("01_假数据库/main.py", "启动层", "挂载 user 和 book 路由。"),
            ("01_假数据库/routers/book.py", "路由层 + 假数据库", "用列表字典模拟书籍表，练习 list/search/detail。"),
            ("01_假数据库/routers/user.py", "路由层 + 模拟认证", "延续 token 模拟当前用户。"),
        ],
        "knowledge": [
            "假数据库本质上就是一个 Python list，里面每个 dict 模拟一行数据。",
            "get_db 现在 return fake_books，是为了让你提前适应 Depends(get_db) 的写法。",
            "后面真实数据库里，get_db 不再返回 list，而是 yield 一个 AsyncSession。",
            "for book in db 是线性遍历，适合学习，不是数据库查询。",
            "HTTPException 用来处理查不到数据的分支。",
        ],
        "master": [
            "能说清楚 db 变量是 Depends(get_db) 注入进来的，不是路由函数内部自己创建的。",
            "能区分假数据库 list 和真实数据库 session。",
            "能理解为什么这里先模拟，再进入 SQLAlchemy 会更容易。",
        ],
        "pitfalls": [
            "以为 get_db 必须叫这个名字。名字不重要，重要的是 Depends 依赖关系。",
            "以为 db: list 的 list 会自动创建数据。类型注解只是说明/校验辅助，不负责生成数据。",
            "把 Python 的 for 搜索误认为真实 SQL 查询。",
        ],
        "issues": [
            ("P0", "当前没有明显会阻断学习主流程的问题。"),
            ("P1", "fake_books 是全局变量，适合演示，但真实项目不能用它当数据库。"),
            ("P1", "搜索 keyword in title 是大小写敏感、非常简化的匹配方式。"),
            ("P2", "后续重点是把 get_db 从 return list 升级为 yield AsyncSession。"),
        ],
        "questions": [
            "db: list = Depends(get_db) 中的 db 是谁传进来的？",
            "为什么这个阶段 get_db 可以直接 return fake_books？",
            "如果 book_id 查不到，为什么要 raise HTTPException？",
            "假数据库和真实数据库 session 最大的区别是什么？",
        ],
    },
    {
        "folder": "10_orm入门",
        "filename": "10_SQLAlchemy异步ORM入门复习知识点.docx",
        "title": "10 SQLAlchemy 异步 ORM 入门复习知识点",
        "position": "正式进入 ORM 阶段。目标是理解数据库引擎、会话工厂、ORM 模型、建表之间的关系。",
        "map": [
            "models/base.py 定义所有 ORM 模型共同继承的 Base。",
            "models/book.py 定义 Book 表结构。",
            "database.py 创建异步 engine、sessionmaker、get_db、create_tables。",
            "main.py 在 lifespan 启动阶段调用 create_tables。",
            "routers/book.py 用 Depends(get_db) 测试能否拿到数据库 session。",
        ],
        "files": [
            ("main.py", "启动层", "用 lifespan 在应用启动时建表，并挂载路由。"),
            ("database.py", "数据库层", "创建 engine、AsyncSessionLocal、create_tables、get_db。"),
            ("models/base.py", "模型基类", "定义 DeclarativeBase，作为 ORM 模型共同父类。"),
            ("models/book.py", "模型层", "定义 Book 表字段 id/title/author/price/publisher。"),
            ("routers/book.py", "路由层", "通过 /book/db-test 验证数据库 session 注入。"),
            ("routers/user.py", "路由层", "当前阶段仍是用户示例路由。"),
        ],
        "knowledge": [
            "create_async_engine 负责创建数据库连接引擎，不等于真正的一次查询。",
            "async_sessionmaker 是会话工厂，负责按需生产 AsyncSession。",
            "AsyncSession 可以理解为一次请求中操作数据库的工作台。",
            "DeclarativeBase 和 mapped_column 让 Python 类映射成数据库表。",
            "Base.metadata.create_all 会根据已导入的模型创建表。",
            "lifespan 是应用启动/关闭生命周期的现代写法。",
        ],
        "master": [
            "能画出 main.py 启动 -> create_tables -> Base.metadata.create_all 的流程。",
            "能解释为什么 create_tables 里要 import models.book。",
            "能说明 engine、sessionmaker、session 三者区别。",
            "能理解 get_db 里 yield session 后，路由函数才真正使用 db。",
        ],
        "pitfalls": [
            "以为定义了 Book 类就一定会建表。模型必须被导入进 metadata，create_all 才知道它存在。",
            "把 session 理解成数据库本身。session 是操作数据库的一次上下文。",
            "以为 commit 必须写在路由函数里。你这里放在 get_db 的 yield 之后统一处理。",
        ],
        "issues": [
            ("P0", "当前没有明显会阻断 db-test 主流程的问题。"),
            ("P1", "echo=True 会打印 SQL，适合学习，真实项目一般按环境配置。"),
            ("P1", "get_db 对读请求也会 commit，课程阶段可以接受，后续可更精细区分。"),
            ("P2", "后续可引入 migrations，而不是每次依赖 create_all。"),
        ],
        "questions": [
            "engine、AsyncSessionLocal、session 分别是什么？",
            "为什么 create_tables 里要 import models.book？",
            "get_db 为什么用 yield，而不是只 return session？",
            "lifespan(app) 里的 yield 前后分别适合做什么？",
        ],
    },
    {
        "folder": "11_orm查询入门(新增数据库里面的数据）",
        "filename": "11_ORM查询与新增复习知识点.docx",
        "title": "11 ORM 查询与新增复习知识点",
        "position": "ORM 从能连接数据库进入能写入、能查询数据的阶段。目标是理解 add、flush、select、execute、scalars。",
        "map": [
            "BookCreate 用 Pydantic 校验新增书籍请求体。",
            "add_book 把请求体 data 转成 Book ORM 对象。",
            "db.add(book) 把对象加入 session 管理。",
            "await db.flush() 把 SQL 发到数据库，让 book.id 等字段可用。",
            "select(Book) + db.execute(stmt) 查询数据。",
        ],
        "files": [
            ("main.py", "启动层", "启动时建表，挂载 user/book 路由。"),
            ("database.py", "数据库层", "延续异步 engine、sessionmaker、get_db 事务管理。"),
            ("models/book.py", "模型层", "Book ORM 表模型。"),
            ("routers/book.py", "路由层 + ORM CRUD 入门", "新增书籍、查询列表、按 id 查询。"),
            ("routers/user.py", "路由层", "用户示例路由。"),
        ],
        "knowledge": [
            "Pydantic 模型 BookCreate 是接口入参模型，不是数据库表模型。",
            "Book 是 ORM 模型，代表数据库 book 表中的一行对象。",
            "db.add(book) 只是把对象放进 session，真正提交由 commit 完成。",
            "flush 会把待执行 SQL 发送给数据库，但还没有最终提交事务。",
            "select(Book) 构造查询语句，await db.execute(stmt) 才真正执行。",
            "result.scalars().all() 用来从查询结果中取出 ORM 对象列表。",
            "scalar_one_or_none() 适合查询最多一条记录的场景。",
        ],
        "master": [
            "能区分 BookCreate 和 Book 的职责。",
            "能解释 add -> flush -> commit 的顺序。",
            "能说清楚 stmt 和 result 分别是什么。",
            "能理解查询列表为什么用 scalars().all()，详情为什么用 scalar_one_or_none()。",
        ],
        "pitfalls": [
            "以为 db.add 之后数据立刻永久保存。没有 commit，事务可能还没最终完成。",
            "以为 flush 等于 commit。flush 是把 SQL 发出去，commit 是确认事务。",
            "把 ORM 对象和字典混在一起理解。ORM 对象是带表映射关系的 Python 对象。",
        ],
        "issues": [
            ("P0", "当前新增和查询主流程没有明显拼写级阻断问题。"),
            ("P1", "路由直接返回 ORM 对象适合学习，但后续建议用 response_model 或手动组装响应。"),
            ("P1", "BookCreate 放在 routers/book.py 当前可以接受，后续通常移到 schemas。"),
            ("P2", "后续可以把数据库操作下沉到 CRUD 层，让路由更薄。"),
        ],
        "questions": [
            "BookCreate 和 Book 为什么不能混为一个东西？",
            "await db.flush() 和 await session.commit() 的区别是什么？",
            "select(Book) 本身会不会访问数据库？",
            "result.scalars().all() 里的 scalars 是在取什么？",
        ],
    },
    {
        "folder": "12_orm删除与修改入门",
        "filename": "12_ORM修改与删除复习知识点.docx",
        "title": "12 ORM 修改与删除复习知识点",
        "position": "完整 CRUD 阶段。目标是理解查询目标对象后，如何修改它的属性，或把它从 session 中删除。",
        "map": [
            "先用 select(Book).where(Book.id == book_id) 找到目标书籍。",
            "找不到时 raise HTTPException(404)。",
            "修改时直接给 ORM 对象属性重新赋值。",
            "删除时 await db.delete(book)。",
            "事务提交仍由 get_db 在 yield 之后统一完成。",
        ],
        "files": [
            ("main.py", "启动层", "启动建表并挂载路由。"),
            ("database.py", "数据库层", "统一提供 AsyncSession 和 commit/rollback。"),
            ("models/book.py", "模型层", "Book 表结构。"),
            ("routers/book.py", "路由层 + 完整 CRUD", "新增、列表、详情、修改、删除接口。"),
            ("routers/user.py", "路由层", "用户示例路由。"),
        ],
        "knowledge": [
            "修改 ORM 对象时，不一定要写 update 语句；查到对象后改属性，session 会追踪变化。",
            "删除 ORM 对象时，需要先查到对象，再 await db.delete(book)。",
            "404 分支是 CRUD 中非常重要的异常处理：查不到不能假装成功。",
            "事务成功时 commit，异常时 rollback，这个逻辑被封装在 get_db 里。",
            "PUT 通常表示整体更新，DELETE 表示删除资源。",
        ],
        "master": [
            "能说清楚更新接口为什么要先查询，再赋值。",
            "能理解 session 会追踪 ORM 对象属性变化。",
            "能解释删除接口为什么不是直接 return 成功，而是先判断数据是否存在。",
            "能看出 get_db 的事务管理如何影响新增、修改、删除。",
        ],
        "pitfalls": [
            "以为改了 book.title 就一定已经落库。它需要事务最终 commit。",
            "以为 delete 只要知道 id 就可以。当前写法是先查 ORM 对象，再删除对象。",
            "忘记给路径参数标注 int，可能造成类型理解混乱。",
        ],
        "issues": [
            ("P0", "routers/book.py 的 update_book 中写了 db.excute(stmt)，应为 db.execute(stmt)，否则修改接口会报错。"),
            ("P1", "delete_book(book_id, ...) 没有把 book_id 标注为 int，建议写成 book_id: int。"),
            ("P1", "重复导入 HTTPException，代码能跑但会影响阅读清晰度。"),
            ("P2", "后续可把 CRUD 操作拆到 crud/book.py，路由只负责接参和返回。"),
        ],
        "questions": [
            "为什么 update_book 要先 select 查出 book？",
            "book.title = data.title 后，谁负责最终 commit？",
            "db.excute 和 db.execute 的差别会造成什么结果？",
            "delete_book 里 book_id 不写 int 会有什么隐患？",
        ],
    },
    {
        "folder": "13_用户注册，登录，token的最小闭环",
        "filename": "13_用户注册登录Token闭环复习知识点.docx",
        "title": "13 用户注册、登录、Token 最小闭环复习知识点",
        "position": "当前最完整的后端闭环阶段。目标是理解用户表、注册、登录、生成 token、通过 token 获取当前用户的完整链路。",
        "map": [
            "main.py 启动应用，并在 lifespan 中建表。",
            "database.py 创建数据库连接、会话工厂、get_db，并导入 book/user 模型建表。",
            "models/user.py 定义用户表：username、password、nickname、token。",
            "routers/user.py 定义注册、登录、当前用户依赖、用户信息接口。",
            "routers/book.py 延续书籍 CRUD，和用户模块共享同一个数据库依赖。",
        ],
        "files": [
            ("main.py", "启动层", "创建 FastAPI 应用，启动时 create_tables，挂载 book/user 路由。"),
            ("database.py", "数据库层", "创建异步 engine、sessionmaker、get_db，并注册 book/user 模型。"),
            ("models/base.py", "模型基类", "所有 ORM 模型共同继承的 Base。"),
            ("models/book.py", "模型层", "书籍表结构。"),
            ("models/user.py", "模型层", "用户表结构，username 唯一，token 可为空。"),
            ("routers/book.py", "路由层", "书籍 CRUD 接口。"),
            ("routers/user.py", "认证相关路由层", "注册、登录、make_token、get_current_user、获取用户信息。"),
        ],
        "knowledge": [
            "注册流程：接收 UserRegister -> 查 username 是否存在 -> 创建 User -> db.add -> flush -> 返回用户信息。",
            "登录流程：接收 UserLogin -> 按 username 查用户 -> 比较密码 -> 生成 uuid token -> 写回 user.token。",
            "get_current_user 是认证依赖，负责用 token 查用户，失败就抛 401。",
            "current_user: User = Depends(get_current_user) 代表业务接口不直接处理 token，而是依赖认证结果。",
            "unique=True 是数据库层面的唯一约束，用来保护 username 不重复。",
            "token 存在数据库中，后续请求带 token 才能查回当前用户。",
            "用户模块和书籍模块共享 get_db，说明依赖可以跨模块复用。",
        ],
        "master": [
            "能完整说出 /user/register、/user/login、/user/info 三个接口的执行顺序。",
            "能解释 get_current_user 为什么既依赖 token，又依赖 db。",
            "能区分 UserRegister/UserLogin 这种请求模型和 User ORM 数据库模型。",
            "能理解 user.token = make_token() 为什么不用 db.add(user)。已查询出的 user 处于 session 管理中。",
        ],
        "pitfalls": [
            "以为 token 是登录状态本身。token 只是客户端下次请求时用来证明身份的一串凭证。",
            "以为 Query token 就是标准登录方式。真实项目更常用 Authorization Header。",
            "以为 uuid token 就等于 JWT。uuid 是随机字符串，JWT 是带声明信息和签名的 token 格式。",
            "忽略密码明文存储的风险。课程闭环可接受，真实项目必须哈希加密。",
        ],
        "issues": [
            ("P0", "routers/book.py 的 update_book 仍有 db.excute(stmt) 拼写错误，修改书籍接口会失败。"),
            ("P1", "用户密码当前是明文存储，课程阶段可理解流程，后续应使用 passlib/bcrypt。"),
            ("P1", "token 通过 Query 传递，后续应改为 Header Authorization，更接近真实认证流程。"),
            ("P1", "get_user_info 返回 token，学习阶段方便观察，真实项目通常不在用户信息接口暴露 token。"),
            ("P2", "Schema 写在 router 文件里可以学习，项目变大后建议拆到 schemas/user.py。"),
            ("P2", "后续可加入 token 过期时间、退出登录、修改密码、统一响应封装。"),
        ],
        "questions": [
            "注册接口为什么要先查 username 是否已经存在？",
            "登录成功后 user.token = make_token() 为什么能被提交到数据库？",
            "get_current_user 返回的 user 最后被哪个接口参数接收？",
            "UserRegister/UserLogin 和 User ORM 模型分别负责什么？",
            "uuid token 和 JWT 的核心区别是什么？",
        ],
    },
]


def set_cell_shading(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), fill)
    tc_pr.append(shd)


def set_cell_text(cell, text, bold=False, color=None):
    cell.text = ""
    paragraph = cell.paragraphs[0]
    run = paragraph.add_run(text)
    run.bold = bold
    run.font.size = Pt(9.5)
    if color:
        run.font.color.rgb = RGBColor(*color)
    set_run_font(run)
    cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER


def set_cell_width(cell, width_cm):
    cell.width = Cm(width_cm)
    tc_pr = cell._tc.get_or_add_tcPr()
    tc_w = tc_pr.first_child_found_in("w:tcW")
    if tc_w is None:
        tc_w = OxmlElement("w:tcW")
        tc_pr.append(tc_w)
    tc_w.set(qn("w:w"), str(int(width_cm * 567)))
    tc_w.set(qn("w:type"), "dxa")


def set_run_font(run, font_name="Microsoft YaHei"):
    run.font.name = font_name
    run._element.rPr.rFonts.set(qn("w:eastAsia"), font_name)


def add_heading(doc, text, level=1):
    paragraph = doc.add_heading(level=level)
    paragraph.paragraph_format.keep_with_next = True
    paragraph.paragraph_format.space_before = Pt(8)
    paragraph.paragraph_format.space_after = Pt(4)
    run = paragraph.add_run(text)
    set_run_font(run)
    if level == 1:
        run.font.color.rgb = RGBColor(31, 78, 121)
    else:
        run.font.color.rgb = RGBColor(46, 117, 182)
    return paragraph


def add_bullets(doc, items):
    for item in items:
        paragraph = doc.add_paragraph()
        paragraph.paragraph_format.left_indent = Cm(0.45)
        paragraph.paragraph_format.first_line_indent = Cm(-0.35)
        paragraph.paragraph_format.space_after = Pt(3)
        run = paragraph.add_run("- " + item)
        set_run_font(run)
        run.font.size = Pt(10.5)


def add_numbered(doc, items):
    for index, item in enumerate(items, start=1):
        paragraph = doc.add_paragraph()
        paragraph.paragraph_format.left_indent = Cm(0.55)
        paragraph.paragraph_format.first_line_indent = Cm(-0.45)
        paragraph.paragraph_format.space_after = Pt(3)
        run = paragraph.add_run(f"{index}. {item}")
        set_run_font(run)
        run.font.size = Pt(10.5)


def add_file_table(doc, files):
    table = doc.add_table(rows=1, cols=3)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.style = "Table Grid"
    table.autofit = False
    widths = [4.4, 3.1, 9.5]
    headers = ["文件", "项目层级", "复习重点"]
    for idx, header in enumerate(headers):
        set_cell_width(table.rows[0].cells[idx], widths[idx])
        set_cell_text(table.rows[0].cells[idx], header, bold=True, color=(255, 255, 255))
        set_cell_shading(table.rows[0].cells[idx], "1F4E79")
    for file_name, layer, focus in files:
        row = table.add_row().cells
        for idx, cell in enumerate(row):
            set_cell_width(cell, widths[idx])
        set_cell_text(row[0], file_name)
        set_cell_text(row[1], layer)
        set_cell_text(row[2], focus)
    doc.add_paragraph()


def add_issue_table(doc, issues):
    table = doc.add_table(rows=1, cols=2)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.style = "Table Grid"
    table.autofit = False
    widths = [2.2, 14.8]
    headers = ["级别", "说明"]
    for idx, header in enumerate(headers):
        set_cell_width(table.rows[0].cells[idx], widths[idx])
        set_cell_text(table.rows[0].cells[idx], header, bold=True, color=(255, 255, 255))
        set_cell_shading(table.rows[0].cells[idx], "7030A0")
    for level, text in issues:
        row = table.add_row().cells
        for idx, cell in enumerate(row):
            set_cell_width(cell, widths[idx])
        set_cell_text(row[0], level, bold=True)
        set_cell_text(row[1], text)
    doc.add_paragraph()


def add_callout(doc, title, body):
    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.style = "Table Grid"
    cell = table.rows[0].cells[0]
    set_cell_shading(cell, "EAF2F8")
    paragraph = cell.paragraphs[0]
    title_run = paragraph.add_run(title + "：")
    title_run.bold = True
    title_run.font.size = Pt(10.5)
    title_run.font.color.rgb = RGBColor(31, 78, 121)
    set_run_font(title_run)
    body_run = paragraph.add_run(body)
    body_run.font.size = Pt(10.5)
    set_run_font(body_run)
    doc.add_paragraph()


def setup_document(doc):
    section = doc.sections[0]
    section.top_margin = Cm(1.7)
    section.bottom_margin = Cm(1.7)
    section.left_margin = Cm(1.8)
    section.right_margin = Cm(1.8)
    styles = doc.styles
    normal = styles["Normal"]
    normal.font.name = "Microsoft YaHei"
    normal._element.rPr.rFonts.set(qn("w:eastAsia"), "Microsoft YaHei")
    normal.font.size = Pt(10.5)
    for style_name in ["List Bullet", "List Number"]:
        style = styles[style_name]
        style.font.name = "Microsoft YaHei"
        style._element.rPr.rFonts.set(qn("w:eastAsia"), "Microsoft YaHei")
        style.font.size = Pt(10.5)


def create_doc(stage):
    folder = ROOT / stage["folder"]
    doc = Document()
    setup_document(doc)

    title = doc.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title_run = title.add_run(stage["title"])
    title_run.bold = True
    title_run.font.size = Pt(20)
    title_run.font.color.rgb = RGBColor(31, 78, 121)
    set_run_font(title_run)

    subtitle = doc.add_paragraph()
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    subtitle_run = subtitle.add_run("FastAPI 学习代码复盘资料")
    subtitle_run.font.size = Pt(11)
    subtitle_run.font.color.rgb = RGBColor(89, 89, 89)
    set_run_font(subtitle_run)

    add_callout(doc, "本阶段定位", stage["position"])

    add_heading(doc, "本文件夹作用地图", 1)
    add_numbered(doc, stage["map"])

    add_heading(doc, "文件地图", 1)
    add_file_table(doc, stage["files"])

    add_heading(doc, "核心知识点", 1)
    add_bullets(doc, stage["knowledge"])

    add_heading(doc, "真正要掌握", 1)
    add_bullets(doc, stage["master"])

    add_heading(doc, "容易只会抄但没完全懂", 1)
    add_bullets(doc, stage["pitfalls"])

    doc.add_page_break()
    add_heading(doc, "值得注意的问题", 1)
    add_issue_table(doc, stage["issues"])

    add_heading(doc, "老师提问", 1)
    add_numbered(doc, stage["questions"])

    paragraph = doc.add_paragraph()
    run = paragraph.add_run("复习建议：先按“作用地图”回忆执行顺序，再对照源码看每个函数的入口、参数来源和返回值。")
    run.italic = True
    run.font.size = Pt(10)
    run.font.color.rgb = RGBColor(89, 89, 89)
    set_run_font(run)

    output = folder / stage["filename"]
    doc.save(output)
    return output


def main():
    outputs = []
    for stage in STAGES:
        outputs.append(create_doc(stage))
    print("Generated review docs:")
    for output in outputs:
        print(output)


if __name__ == "__main__":
    main()
