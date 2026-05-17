from pydantic import BaseModel, Field


class BookCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=100)
    author: str = Field(..., min_length=1, max_length=50)
    price: int = Field(..., ge=0)
    publisher: str = Field(..., min_length=1, max_length=100)


class BookOut(BaseModel):
    id: int
    title: str
    author: str
    price: int
    publisher: str

    model_config = {
        "from_attributes": True
    }