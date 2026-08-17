from pydantic import BaseModel, Field, HttpUrl
from datetime import date
from uuid import uuid4


class Author(BaseModel):
    name: str
    bio: str = Field(default=None, max_length=200)


class Book(BaseModel):
    title: str = Field(max_length=40)
    author: Author
    description: str = Field(default=None, max_length=200)
    price: int
    discount: float = Field(default=0, ge=0, le=100)
    tags : list[str]
    publish_at : date


class UserIn(BaseModel):
    name: str
    username: str | None
    email: str
    password: str


class UserOut(BaseModel):
    name: str
    username: str | None
    email: str


class UserDB(BaseModel):
    name: str
    username: str | None
    email: str
    hashed_password: str









