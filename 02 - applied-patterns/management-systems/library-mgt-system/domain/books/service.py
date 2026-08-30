from .model import Book
from .repository import BookRepository
from core.exceptions import BookNotFoundError, BookAlreadyExistsError


class BookService:

    def __init__(self, repository: BookRepository):
        self.book_repository = repository

    def add_book(self,
                 book_id: str,
                 book_title: str,
                 book_author: str,
                 book_year: int) -> Book:

        book = Book(book_id, book_title, book_author, book_year)

        create = self.book_repository.create(book)

        if not create:
            raise BookAlreadyExistsError(f"Book with {book_id} already exists.")

        return book

    def get_by_id(self, book_id: str) -> Book:

        book = self.book_repository.read_by_id(book_id)

        if book is None:
            raise BookNotFoundError(f"Book with {book_id} not found.")

        return book

    def get_by_title(self, book_title: str) -> list[Book]:

        books = self.book_repository.read_by_title(book_title)

        if not books:
            raise BookNotFoundError(f"Book with title '{book_title}' not found.")

        return books

    def get_by_author(self, book_author: str) -> list[Book]:

        books = self.book_repository.read_by_author(book_author)

        if not books:
            raise BookNotFoundError(f"Book with author '{book_author}' not found.")

        return books

    def get_by_year(self, book_year: int) -> list[Book]:

        books = self.book_repository.read_by_year(book_year)

        if not books:
            raise BookNotFoundError(f"Book with year {book_year} not found.")

        return books

    def update_book(self,
                    book_id: str,
                    book_title: str,
                    book_author: str,
                    book_year: int  | None) -> Book:

        book = self.book_repository.read_by_id(book_id)

        if book is None:
            raise BookNotFoundError(f"Book with {book_id} not found.")
        
        if book_title:
            book.title = book_title
        
        if book_author:
            book.author = book_author
        
        if book_year:
            book.year = book_year
        
        self.book_repository.update(book)
        return book

    def delete_book(self, book_id: str) -> Book:

        book = self.book_repository.read_by_id(book_id)

        if book is None:
            raise BookNotFoundError(f"Book with {book_id} not found.")

        self.book_repository.delete(book_id)
        return book