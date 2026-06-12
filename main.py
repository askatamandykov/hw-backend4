from fastapi import FastAPI, Request, Response, Query, Path, Form, HTTPException
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates


app = FastAPI(title='HW-Backend4', version='0.1.0')
templates = Jinja2Templates(directory="templates")


BOOKS = [
    {"id": 1,"title": "Чистый код", "author": "Роберт Мартин", "year": 2008, "available": True},
    {"id": 2,"title": "Грокаем алгоритмы", "author": "Адитья Бхаргава", "year": 2017, "available": True},
    {"id": 3,"title": "Python. К вершинам мастерства", "author": "Лучано Рамальо", "year": 2021, "available": False},
    {"id": 4,"title": "Совершенный код", "author": "Стив Макконнелл", "year": 2004, "available": True},
    {"id": 5,"title": "Чистая архитектура", "author": "Роберт Мартин", "year": 2017, "available": True}
]


@app.get("/books",  response_class = HTMLResponse)
def books_list(request: Request, page: int = Query(1, ge=1)):
    per_page = 10
    start = (page - 1) * per_page
    end = page * per_page
    books = BOOKS[start:end]
    return templates.TemplateResponse(
        request=request,
        name="books_list.html",
        context={
            "books": books,
            "page": page,
            "per_page": per_page
        }
    )


@app.get("/books/new", response_class = HTMLResponse)
def new_book_form(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="new_book.html",
        context={}
    )

@app.post("/books/new", response_class = HTMLResponse)
def new_book(title: str = Form(...), author: str = Form(...), year: int = Form(None)):
    new_id = len(BOOKS) + 1
    BOOKS.append({
        "id": new_id,
        "title": title,
        "author": author,
        "year": year,
        "available": True,
    })
    return RedirectResponse(url="/books", status_code=303)


@app.get("/books/{id}", response_class = HTMLResponse)
def get_book(request: Request, id: int = Path(..., gt=0)):
    for book in BOOKS:
        if book["id"] == id:
            return templates.TemplateResponse(
                request=request,
                name="book.html",
                context={
                    "book": book
                }
            )
    raise HTTPException(status_code=404, detail="Book not found")




