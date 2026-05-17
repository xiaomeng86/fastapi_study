from sqlalchemy.ext.asyncio import create_async_engine,async_sessionmaker,AsyncSession
from models.base import Base

DATABASE_URL = "sqlite+aiosqlite:///./test.db"

engine = create_async_engine(
    DATABASE_URL,
    echo=True
)

AsyncSessionLocal = async_sessionmaker(   #session是不是就是操作数据库的行为的代号
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False
)


async def create_tables():
    import models.book
    import models.user

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)



async def get_db():
    async with AsyncSessionLocal() as session:       #这里的session就是以后接口里的db，这个逻辑没搞懂
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise