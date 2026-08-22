from pydantic import BaseModel


class BookCreate(BaseModel):
    code: str
    title: str
    author: str
    price: float
    quantity: int


class BookResponse(BaseModel):
    id: int
    code: str
    title: str
    author: str
    price: float
    quantity: int

    class Config:
        from_attributes = True