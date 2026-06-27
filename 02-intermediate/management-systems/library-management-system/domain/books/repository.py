from abc import ABC, abstractmethod

from model import Book


class BookRepository(ABC):

    @abstractmethod
    def create(self, book : Book) -> None:
        pass

    @abstractmethod
    def read_by_id(self, book_id : str) -> Book | None:
        pass

    @abstractmethod
    def read_by_title(self, book_title : str) -> Book | None:
        pass

    @abstractmethod
    def read_by_author(self, book_author : str) -> list[Book] | None:
        pass

    @abstractmethod
    def read_by_year(self, book_year : int) -> list[Book] | None:
        pass

    @abstractmethod
    def update(self, book : Book) -> None:
        pass

    @abstractmethod
    def delete(self, book_id : str) -> None:
        pass