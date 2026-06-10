from pydantic import BaseModel, EmailStr
from datetime import datetime


class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str


class UserRead(BaseModel):
    id: int
    username: str
    email: EmailStr

    class Config:
        from_attributes = True


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str


class CategoryCreate(BaseModel):
    title: str


class CategoryRead(BaseModel):
    id: int
    title: str

    class Config:
        from_attributes = True


class ArticleCreate(BaseModel):
    title: str
    description: str
    category_id: int


class ArticleRead(BaseModel):
    id: int
    title: str
    description: str
    date_of_publish: datetime
    category_id: int
    author_id: int

    class Config:
        from_attributes = True


class CommentCreate(BaseModel):
    text: str
    article_id: int


class CommentRead(BaseModel):
    id: int
    text: str
    date_of_publish: datetime
    article_id: int
    author_id: int

    class Config:
        from_attributes = True
