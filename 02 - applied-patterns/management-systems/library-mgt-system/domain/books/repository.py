from abc import ABC, abstractmethod
from .model import Book
import json
import os
from dataclasses import asdict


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
    
    
class JsonBookRepository(BookRepository):
    
    def __init__(self, filepath: str = "data/books.json"):
        self.filepath = filepath
        
        if not os.path.exists(self.filepath):
            with open(self.filepath, "w") as f:
                json.dump({}, f)

    # --- HIDDEN HELPER METHODS ---

    def _load_data(self) -> dict[str, Book]:
        """Reads the JSON file and converts the data back into Book objects."""
        
        with open(self.filepath, "r") as f:
            raw_dict = json.load(f)
            
        books = {}
        for book_id, data in raw_dict.items():
            books[book_id] = Book(**data)
        return books

    def _save_data(self, books: dict[str, Book]) -> None:
        """Converts Book objects into dictionaries and saves them to JSON."""
        
        with open(self.filepath, "w") as f:
            raw_dict = {book_id: asdict(book) for book_id, book in books.items()}
            json.dump(raw_dict, f, indent=4) 

    # --- YOUR NORMAL REPOSITORY METHODS ---

    def create(self, book : Book) -> bool:
        
        books = self._load_data()

        if book.id in books:
            return False

        books[book.id] = book

        self._save_data(books)
        return True
        

    def read_by_id(self, book_id : str) -> Book | None:
        
        books = self._load_data()

        if book_id not in books:
            return None

        return books[book_id]

    def read_by_title(self, book_title : str) -> list[Book]:
        
        books = self._load_data()

        book_list = []

        for book in books.values():
            if book_title == book.title:
                book_list.append(book)

        return book_list

    def read_by_author(self, book_author : str) -> list[Book]:
        
        books = self._load_data()

        book_list = []

        for book in books.values():
            if book_author == book.author:
                book_list.append(book)

        return book_list

    def read_by_year(self, book_year : int) -> list[Book]:
        
        books = self._load_data()

        book_list = []

        for book in books.values():
            if book_year == book.year:
                book_list.append(book)

        return book_list

    def update(self, book : Book) -> bool:
        
        books = self._load_data()

        if book.id not in books:
            return False

        books[book.id] = book
        self._save_data(books)
        return True        

    def delete(self, book_id : str) -> bool:
        
        books = self._load_data()

        if book_id not in books:
            return False

        del books[book_id]
        self._save_data(books)
        return True 