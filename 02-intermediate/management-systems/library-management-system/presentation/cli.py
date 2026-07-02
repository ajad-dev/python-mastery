from domain.books.repository import InMemoryBookRepository
from domain.members.repository import InMemoryMemberRepository
from domain.loans.repository import InMemoryLoanRepository

from domain.books.service import BookService
from domain.members.service import MemberService
from domain.loans.service import LoanService

from core.exceptions import LibraryError, BookLimitExceededError, InvalidMemberFineError, BookNotFoundError, BookAlreadyExistsError, MemberNotFoundError, MemberAlreadyExistsError, InvalidMemberDataError, LoanNotFoundError, LoanAlreadyExistsError, BookAlreadyBorrowedError, InvalidBookDataError, InvalidMemberEmailError


class LibraryManagementSystem:

    def __init__(self):

        self.book_repository = InMemoryBookRepository()
        self.member_repository = InMemoryMemberRepository()
        self.loan_repository = InMemoryLoanRepository()

        self.book_service = BookService(self.book_repository)
        self.member_service = MemberService(self.member_repository)
        self.loan_service = LoanService(self.loan_repository, self.book_service, self.member_service)

    # book related

    def add_book_menu(self) -> None:
        
        while True:

            book_id = input("Enter Book ID: ").strip()
            book_title = input("Enter Book Title: ").strip()
            book_author = input("Enter Book Author: ").strip()

            try:
                if not (len(book_id) > 0 and len(book_title) > 0 and len(book_author) > 0):
                    raise InvalidBookDataError("Book ID, Title, and Author cannot be empty.")
            except InvalidBookDataError as e:
                print(f"Error: {e}")
                continue

            try:
                book_year = int(input("Enter Book Year: "))
            except ValueError:
                print("Invalid input. Please enter a valid year.")
                continue
            
            try:
                book = self.book_service.add_book(book_id, book_title, book_author, book_year)
            except BookAlreadyExistsError as e:
                print(f"Error: {e}")
                continue

            print(f"Book '{book.title}' added successfully.")
            break



    def get_book_by_id_menu(self) -> None:

        while True:
            
            book_id = input("Enter Book ID: ").strip()

            try:
                if len(book_id) == 0:
                    raise InvalidBookDataError("Book ID cannot be empty.")
            except InvalidBookDataError as e:
                print(f"Error: {e}")
                continue

            try:
                book = self.book_service.get_by_id(book_id)
            except BookNotFoundError as e:
                print(f"Error: {e}")
                continue

            print(f"book id : {book.id} | book title : {book.title} | book author : {book.author} | book year : {book.year}")
            break



    def get_book_by_title_menu(self) -> None:
        
        while True:

            book_title = input("Enter Book Title: ").strip()

            try:
                if len(book_title) == 0:
                    raise InvalidBookDataError("Book Title cannot be empty.")
            except InvalidBookDataError as e:
                print(f"Error: {e}")
                continue

            try:
                books = self.book_service.get_by_title(book_title)
            except BookNotFoundError as e:
                print(f"Error: {e}")
                continue

            for book in books:
                print(f"book id : {book.id} | book title : {book.title} | book author : {book.author} | book year : {book.year}")
            break



    def get_book_by_author_menu(self) -> None:

        while True:
        
            book_author = input("Enter Book Author: ").strip()

            try:
                if len(book_author) == 0:
                    raise InvalidBookDataError("Book Author cannot be empty.")
            except InvalidBookDataError as e:
                print(f"Error: {e}")
                continue

            try:
                books = self.book_service.get_by_author(book_author)
            except BookNotFoundError as e:
                print(f"Error: {e}")
                continue

            for book in books:
                print(f"book id : {book.id} | book title : {book.title} | book author : {book.author} | book year : {book.year}")
            break
        


    def get_book_by_year_menu(self) -> None:
        
        while True:

            try:
                book_year = int(input("Enter Book Year: "))
            except ValueError:
                print("Invalid input. Please enter a valid year.")
                continue
            
            try:
                books = self.book_service.get_by_year(book_year)
            except BookNotFoundError as e:
                print(f"Error: {e}")
                continue

            for book in books:
                print(f"book id : {book.id} | book title : {book.title} | book author : {book.author} | book year : {book.year}")
            break            



    def update_book_menu(self) -> None:
            
        while True:

            book_id = input("Enter Book ID: ").strip()
            book_title = input("Enter Book Title (leave empty if same): ").strip()
            book_author = input("Enter Book Author (leave empty if same): ").strip()
            
            year_input = input("Enter Book Year (leave empty if same): ").strip()
            
            book_year = None 
            
            if year_input:
                try:
                    book_year = int(year_input)
                except ValueError:
                    print("Error: Book Year must be a valid number.")
                    continue 
            
            try:
                book = self.book_service.update_book(book_id, book_title, book_author, book_year)
            except BookNotFoundError as e:
                print(f"Error: {e}")
                continue

            print(f"Update Successful. book id : {book.id} | book title : {book.title} | book author : {book.author} | book year : {book.year}")
            break



    def remove_book_menu(self) -> None:
        
        while True:

            book_id = input("Enter Book ID: ").strip()

            try:
                if len(book_id) == 0:
                    raise InvalidBookDataError("Book ID cannot be empty.")
            except InvalidBookDataError as e:
                print(f"Error: {e}")
                continue

            try:
                self.book_service.delete_book(book_id)
            except BookNotFoundError as e:
                print(f"Error: {e}")
                continue

            print(f"Book with ID '{book_id}' removed successfully.")
            break
