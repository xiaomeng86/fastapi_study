from sqlalchemy.ext.asyncio import create_async_engine,async_sessionmaker,AsyncSession

from models.base import Base

DATABASE_URL = "sqlite+aiosqlite:///./test.db"

engine = create_async_engine(
    DATABASE_URL,
    echo=True
)

AsyncSessionLocal = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False
)
async def create_tables():
    import models.book

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
async def get_db():
    async with AsyncSessionLocal() as session:
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise