from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import String, ForeignKey
from datetime import datetime


class Base(DeclarativeBase):
    pass


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(
        String(50),
        unique=True,
        index=True
    )
    email: Mapped[str] = mapped_column(
        String(255),
        unique=True
    )

    hashed_password: Mapped[str]


class Category(Base):
    __tablename__ = 'categories'

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str]


class Article(Base):
    __tablename__ = "articles"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(255))
    description: Mapped[str]

    date_of_publish: Mapped[datetime] = mapped_column(
        default=datetime.utcnow
    )

    category_id: Mapped[int] = mapped_column(
        ForeignKey("categories.id")
    )
    author_id: Mapped[int] = mapped_column(
        ForeignKey("users.id")
    )


class Comment(Base):
    __tablename__ = "comments"

    id: Mapped[int] = mapped_column(primary_key=True)
    text: Mapped[str]

    date_of_publish: Mapped[datetime] = mapped_column(
        default=datetime.utcnow
    )

    article_id: Mapped[int] = mapped_column(
        ForeignKey("articles.id")
    )
    author_id: Mapped[int] = mapped_column(
        ForeignKey("users.id")
    )
