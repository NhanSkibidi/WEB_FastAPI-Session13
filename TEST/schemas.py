from pydantic import BaseModel

class BookBase(BaseModel):
    title: str
    author: str
    category: str

class BookCreate(BookBase):
    pass

class Book(BookBase):
    id: int

    class Config:
        orm_mode = True
        from_attributes = True
