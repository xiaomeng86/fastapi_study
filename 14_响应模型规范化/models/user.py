from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped,mapped_column

from models.base import Base

class User(Base):
    __tablename__ = "user"

    id: Mapped[int] = mapped_column(Integer, primary_key=True,autoincrement=True)
    username: Mapped[str] = mapped_column(String(50),unique=True)
    password: Mapped[str] = mapped_column(String(100))
    nickname: Mapped[str] = mapped_column(String(50))
    token: Mapped[str | None] = mapped_column(String(100), nullable=True)
