from typing import Optional, Dict
from .book import Book
from .book_id import BookId
from .for_renting import ForRenting


class RentingFacade(ForRenting):
    def __init__(self):
        self.available_books: Dict[BookId, Book] = {}
        self.rented_books: Dict[BookId, Book] = {}

    def rent(self, id: BookId) -> Optional[Book]:
        if id not in self.available_books:
            return None

        book = self.available_books.pop(id)
        self.rented_books[id] = book

        return book