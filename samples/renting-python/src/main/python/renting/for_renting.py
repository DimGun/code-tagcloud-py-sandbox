from abc import ABC, abstractmethod
from typing import Optional
from .book import Book
from .book_id import BookId


class ForRenting(ABC):
    @abstractmethod
    def rent(self, id: BookId) -> Optional[Book]:
        pass