from pydantic import BaseModel

class BookCreateDTO(BaseModel):
    title: str 
    author: str
    category: str
    quantity: int
