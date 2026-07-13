from typing import Optional, Any
from sqlalchemy.orm import Session
from model import BookModel
from fastapi import HTTPException
from schemas import BookCreateDTO
from sqlalchemy.exc import SQLAlchemyError

def create_response(status_code: int, message: str, data: Optional[Any], error: Optional[Any]):
    return {
        "status_code": status_code,
        "error": error,
        "message": message,
        "data": data
    }

def get_books(db: Session):
    books_all = db.query(BookModel).all()
    if books_all is None:
        raise HTTPException(status_code=404, detail="Hiện tại không có sách nào!")
    return books_all

def get_book(db: Session, book_id: int):
    book_value = db.query(BookModel).filter(BookModel.id == book_id).first()
    if book_value is None:
        raise HTTPException(status_code=404, detail="Không có sách nào mang id này!")
    return book_value

def create_book(db: Session, book: BookCreateDTO):
    try: 
        new_book = BookModel(
            id = book.id,
            title = book.title,
            author = book.author,
            category = book.category,
            quantity = book.quantity
        )

        db.add(new_book)
        db.commit()
        db.refresh(new_book)
        new_book_dict = {
            "id": new_book.id,
            "title": new_book.title,
            "author": new_book.author,
            "category": new_book.category,
            "quantity": new_book.quantity
        }
        
        return new_book_dict
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="Lỗi database không xác định!")

def update_book(db: Session, book_id: int, book: BookCreateDTO):
    try:
        book_value = get_book(db, book_id)

        book_value.id = book.id
        book_value.title = book.title
        book_value.author = book.author
        book_value.category = book.category
        book_value.quantity = book.quantity

        db.commit()
        db.refresh(book_value)

        book_dict = {
            "id": book_value.id,
            "title": book_value.title,
            "author": book_value.author,
            "category": book_value.category,
            "quantity": book_value.quantity
        }
        return book_dict

    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="Lỗi database không xác định!")
    
def delete_book(db: Session, book_id: int):
    try:
        book_value = get_book(db, book_id)

        db.delete(book_value)
        db.commit()

        book_dict = {
            "id": book_value.id,
            "title": book_value.title,
            "author": book_value.author,
            "category": book_value.category,
            "quantity": book_value.quantity
        }
        return book_dict
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="Lỗi database không xác định!")
    
def get_book_search(db: Session, key_category: str):
    all_books = db.query(BookModel).filter(BookModel.category.like(f"%{key_category}%"))

    books_dict = []

    for value in all_books:
        book_dict = {
            "id": value.id,
            "title": value.title,
            "author": value.author,
            "category": value.category,
            "quantity": value.quantity
        }
        books_dict.append(book_dict)

    return books_dict

        