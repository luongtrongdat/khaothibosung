from fastapi import FastAPI

from database.database import Base, engine
from models.book import Book

from routers.book import router as book_router


app = FastAPI(
    title="BÀI KHẢO THÍ CỦA ĐẠT NHÓ🧸🦋"
)

Base.metadata.create_all(
    bind=engine
)

app.include_router(
    book_router
)


@app.get("/")
def home():

    return {
        "message": "API đang hoạt động"
    }