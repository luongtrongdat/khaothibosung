from sqlalchemy.orm import Session

from models.book import Book
from schemas.book import BookCreate


def get_book_by_code(db: Session, code: str):
    return db.query(Book).filter(Book.code == code).first()


def create_book(db: Session, book_data: BookCreate):

    new_book = Book(
        code=book_data.code,
        title=book_data.title,
        author=book_data.author,
        price=book_data.price,
        quantity=book_data.quantity
    )

    db.add(new_book)
    db.commit()
    db.refresh(new_book)

    return new_book


def get_all_books(db: Session):
    return db.query(Book).all()