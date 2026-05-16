from sqlalchemy import Integer,String
from sqlalchemy.orm import Mapped,mapped_column

from models.base import Base

class Book(Base):
    __tablename__ = "book"

    id : Mapped[int] = mapped_column(Integer,primary_key=True)
    title : Mapped[str] = mapped_column(String(100))
    author : Mapped[str] = mapped_column(String(50))
    price : Mapped[int] = mapped_column(Integer)
    publisher: Mapped[str] = mapped_column(String(100))