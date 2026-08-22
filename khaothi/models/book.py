from sqlalchemy import Column, Integer, String, Float

from database.database import Base


class Book(Base):
    __tablename__ = "books"

    id = Column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    code = Column(
        String(10),
        unique=True,
        nullable=False
    )

    title = Column(
        String(100),
        nullable=False
    )

    author = Column(
        String(100),
        nullable=False
    )

    price = Column(
        Float,
        nullable=False
    )

    quantity = Column(
        Integer,
        nullable=False
    )