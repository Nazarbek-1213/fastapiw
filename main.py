from http.client import responses
from platform import processor

from django.template.defaultfilters import title
from fastapi import FastAPI, Query, Path, HTTPException
from typing import Annotated

from openpyxl.comments import author
from sqlalchemy import False_

from database import books, users
from model import Book, Author, UserDB, UserIn, UserOut

app = FastAPI()


@app.get('/')
def main():
    return {'messege': 'bookshelfapi'}


@app.get('/book/{book_id}', response_model=Book)
async def book(book_id: Annotated[int, Path(ge=1)]):
    if not book_id:
        raise HTTPException(status_code=404)
    return books[book_id]


@app.get('/books/q')
async def all_books(q: Annotated[list[str], Query(
    title='search panel',
    description='to find info'
    , include_in_schema=False_, max_length=40, min_length=3)], skip: int = 0, limit: int = 100):
    if not q:
        raise HTTPException(status_code=404)
    for k, v in books.items():
        for i in q:
            if i in v:
                return v


@app.post('/create/book', response_model=Book, status_code=201)
async def create_book(book: Book):
    max_id = max(books.keys())
    books[max_id] = book
    return books


@app.put('/change/{book_id}', response_model=Book, status_code=202)
async def change_book(book_id: int, book: Book):
    for k, v in books.items():
        if k == book_id:
            books[k] = book
            return books


@app.patch('/change/{book_id}/price')
async def update_book(book_id: int, price: int):
    for k, v in books.items():
        if k == book_id:
            v['price'] = price
            return v


@app.get('/discountless/all', response_model=Book, response_model_exclude=['discount'])
async def all_discountless(baza:books):
    return baza

@app.get('/discountless/all', response_model=Book, response_model_include=['title', 'price'])
async def all_ins(baza:books):
    return baza
@app.get('/discountless/all', response_model=Book,response_model_exclude_unset=True)
async def all_ins(baza:books):
    return baza














