from fastapi import FastAPI, status, Depends
from database import Base, get_db, engine
import services
from model import BookModel
from schemas import BookCreateDTO
from sqlalchemy.orm import Session
 
app = FastAPI()

Base.metadata.create_all(bind = engine)

@app.get("/")
def get_sever():
    return services.create_response(200, None, "API đang hoạt động", None)

@app.get("/books", tags=["Books"], status_code=status.HTTP_200_OK)
def get_all_book(db: Session = Depends(get_db)):
    all_books= services.get_books(db)

    return services.create_response(200, "Lấy thành công", all_books, None)


@app.get("/books/{book_id}", tags=["Books"], status_code=status.HTTP_200_OK)
def get_book(book_id: int, db: Session = Depends(get_db)):
    book_value = services.get_book(db, book_id)

    return services.create_response(200, "Lấy thành công", book_value, None)

@app.post("/books", tags=["Books"], status_code=status.HTTP_201_CREATED)
def create_book(book: BookCreateDTO, db: Session = Depends(get_db)):
    new_book = services.create_book(db, book)

    return services.create_response(200, "Thêm sách thành công", new_book, None)

@app.put("/books/{book_id}", tags=["Books"], status_code=status.HTTP_200_OK)
def create_book(book_id: int, book: BookCreateDTO, db: Session = Depends(get_db)):
    book_value = services.update_book(db, book_id, book)

    return services.create_response(200, "Cập nhật sách thành công", book_value, None)

@app.delete("/books/{book_id}", tags=["Books"], status_code=status.HTTP_200_OK)
def create_book(book_id: int, db: Session = Depends(get_db)):
    book_value = services.delete_book(db, book_id)

    return services.create_response(200, "Xóa sách thành công", book_value, None)

@app.get("/books/search/", tags=["Books"], status_code=status.HTTP_200_OK)
def search_book(key: str, db: Session = Depends(get_db)):
    filtered = services.get_book_search(db, key)

    return services.create_response(200, "Lấy sách thành công", filtered, None)