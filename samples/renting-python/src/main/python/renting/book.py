from dataclasses import dataclass
from .book_id import BookId
from .author_id import AuthorId


@dataclass
class Book:
    id: BookId
    title: str
    author: AuthorId