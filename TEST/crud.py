from sqlalchemy.orm import Session
from app import models, schemas

def get_book(db: Session, book_id: int):
    return db.query(models.Book).filter(models.Book.id == book_id).first()

def get_books(db: Session, skip: int = 0, limit: int = 100, sort_by_category: bool = False):
    query = db.query(models.Book)
    if sort_by_category:
        query = query.order_by(models.Book.category.asc())
    return query.offset(skip).limit(limit).all()

def search_books_by_title(db: Session, query_str: str, skip: int = 0, limit: int = 100):
    return db.query(models.Book)\
             .filter(models.Book.title.like(f"%{query_str}%"))\
             .offset(skip)\
             .limit(limit)\
             .all()

def create_book(db: Session, book: schemas.BookCreate):
    db_book = models.Book(
        title=book.title,
        author=book.author,
        category=book.category
    )
    db.add(db_book)
    db.commit()
    db.refresh(db_book)
    return db_book

def update_book(db: Session, book_id: int, book: schemas.BookCreate):
    db_book = get_book(db, book_id)
    if not db_book:
        return None
    db_book.title = book.title
    db_book.author = book.author
    db_book.category = book.category
    db.commit()
    db.refresh(db_book)
    return db_book

def delete_book(db: Session, book_id: int):
    db_book = get_book(db, book_id)
    if not db_book:
        return None
    db.delete(db_book)
    db.commit()
    return db_book
