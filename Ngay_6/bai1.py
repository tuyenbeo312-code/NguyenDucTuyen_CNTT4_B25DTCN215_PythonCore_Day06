from pydantic import BaseModel

book = {
    "title": "Dế Mèn Phiêu Lưu Ký",
    "author": "Tô Hoài",
    "price": 45000,
    "pages": 200,
}


class BookCreate(BaseModel):
    title: str
    author: str
    price: float
    pages: int


class BookResponse(BookCreate):
    id: int


book = BookResponse(
    id=1,
    title=book["title"],
    author=book["author"],
    price=book["price"],
    pages=book["pages"],
)
