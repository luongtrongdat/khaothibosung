from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database.database import get_db
from schemas.book import BookCreate, BookResponse

from services.book import (
    get_book_by_code,
    create_book,
    get_all_books,
)


router = APIRouter(
    prefix="/books",
    tags=["Books"]
)

@router.post("/", response_model=BookResponse, status_code=201)
def create_new_book(
    book: BookCreate,
    db: Session = Depends(get_db)
):
    existing_book = get_book_by_code(
        db,
        book.code
    )

    if existing_book:
        raise HTTPException(
            status_code=400,
            detail="Book code already exists"
        )

    return create_book(db, book)


@router.get("/", response_model=list[BookResponse])
def get_books(
    db: Session = Depends(get_db)
):

    return get_all_books(db)
