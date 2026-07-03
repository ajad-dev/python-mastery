from abc import ABC, abstractmethod
from .model import Book


class BookRepository(ABC):

    @abstractmethod
    def create(self, book : Book) -> bool:
        pass

    @abstractmethod
    def read_by_id(self, book_id : str) -> Book | None:
        pass

    @abstractmethod
    def read_by_title(self, book_title : str) -> list[Book]:
        pass

    @abstractmethod
    def read_by_author(self, book_author : str) -> list[Book]:
        pass

    @abstractmethod
    def read_by_year(self, book_year : int) -> list[Book]:
        pass

    @abstractmethod
    def update(self, book : Book) -> bool:
        pass

    @abstractmethod
    def delete(self, book_id : str) -> bool:
        pass


class InMemoryBookRepository(BookRepository):

    def __init__(self):
        self.book_repository : dict[str,Book] = {}

    def create(self, book: Book) -> bool:

        if book.id in self.book_repository:
            return False

        self.book_repository[book.id] = book
        return True

    def read_by_id(self, book_id: str) -> Book | None:

        return self.book_repository.get(book_id)

    def read_by_title(self, book_title: str) -> list[Book]:

        books = []

        for book in self.book_repository.values():
            if book_title == book.title:
                books.append(book)
        return books

    def read_by_author(self, book_author: str) -> list[Book]:

        books = []

        for book in self.book_repository.values():
            if book_author == book.author:
                books.append(book)
        return books

    def read_by_year(self, book_year: int) -> list[Book]:

        books = []

        for book in self.book_repository.values():
            if book_year == book.year:
                books.append(book)
        return books

    def update(self, book: Book) -> bool:

        if book.id not in self.book_repository:
            return False

        self.book_repository[book.id] = book
        return True

    def delete(self, book_id: str) -> bool:

        if book_id not in self.book_repository:
            return False

        del self.book_repository[book_id]
        return True