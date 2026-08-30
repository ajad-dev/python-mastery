from domain.books.repository import JsonBookRepository
from domain.members.repository import JsonMemberRepository
from domain.loans.repository import JsonLoanRepository

from domain.books.service import BookService
from domain.members.service import MemberService
from domain.loans.service import LoanService

from core.exceptions import (
    BookLimitExceededError, 
    InvalidMemberFineError, 
    BookNotFoundError, 
    BookAlreadyExistsError, 
    MemberNotFoundError, 
    MemberAlreadyExistsError, 
    InvalidMemberDataError, 
    LoanNotFoundError, 
    LoanAlreadyExistsError, 
    BookAlreadyBorrowedError, 
    InvalidBookDataError, 
    InvalidMemberEmailError, 
    InvalidLoanDataError
)


class LibraryManagementSystem:

    def __init__(self):

        self.book_repository = JsonBookRepository()
        self.member_repository = JsonMemberRepository()
        self.loan_repository = JsonLoanRepository()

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


    # member related

    def add_member_menu(self) -> None:
        
        while True:

            member_id = input("Enter Member ID: ").strip()
            member_name = input("Enter Member Name: ").strip()
            member_email = input("Enter Member Email: ").strip()

            try:
                if "@" not in member_email or "." not in member_email:
                    raise InvalidMemberEmailError("Invalid email format. Please enter a valid email address.")
            except InvalidMemberEmailError as e:
                print(f"Error: {e}")
                continue

            try:
                if not (len(member_id) > 0 and len(member_name) > 0):
                    raise InvalidMemberDataError("Member ID and Name cannot be empty.")
            except InvalidMemberDataError as e:
                print(f"Error: {e}")
                continue

            try:
                member = self.member_service.create_member(member_id, member_name, member_email)
            except MemberAlreadyExistsError as e:
                print(f"Error: {e}")
                continue

            print(f"Member '{member.name}' added successfully.")
            break



    def get_member_by_id_menu(self) -> None:
        
        while True:

            member_id = input("Enter Member ID: ").strip()

            try:
                if len(member_id) == 0:
                    raise InvalidMemberDataError("Member ID cannot be empty.")
            except InvalidMemberDataError as e:
                print(f"Error: {e}")
                continue

            try:
                member = self.member_service.get_member_by_id(member_id)
            except MemberNotFoundError as e:
                print(f"Error: {e}")
                continue

            print(f"member id : {member.id} | member name : {member.name} | member email : {member.email} | member unpaid fines : {member.unpaid_fines}")
            break



    def get_member_by_name_menu(self) -> None:
        
        while True:

            member_name = input("Enter Member Name: ").strip()

            try:
                if len(member_name) == 0:
                    raise InvalidMemberDataError("Member Name cannot be empty.")
            except InvalidMemberDataError as e:
                print(f"Error: {e}")
                continue

            try:
                members = self.member_service.get_members_by_name(member_name)
            except MemberNotFoundError as e:
                print(f"Error: {e}")
                continue

            for member in members:
                print(f"member id : {member.id} | member name : {member.name} | member email : {member.email} | member unpaid fines : {member.unpaid_fines}")
            break



    def get_member_by_email_menu(self) -> None:
        
        while True:

            member_email = input("Enter Member Email: ").strip()

            try:
                if "@" not in member_email or "." not in member_email:
                    raise InvalidMemberEmailError("Invalid email format. Please enter a valid email address.")
            except InvalidMemberEmailError as e:
                print(f"Error: {e}")
                continue

            try:
                member = self.member_service.get_member_by_email(member_email)
            except MemberNotFoundError as e:
                print(f"Error: {e}")
                continue

            print(f"member id : {member.id} | member name : {member.name} | member email : {member.email} | member unpaid fines : {member.unpaid_fines}")
            break



    def update_member_menu(self) -> None:
        
        while True:

            member_id = input("Enter Member ID: ").strip()
            member_name = input("Enter Member Name (leave empty if same): ").strip()
            member_email = input("Enter Member Email (leave empty if same): ").strip()

            try:
                if len(member_id) == 0:
                    raise InvalidMemberDataError("Member ID cannot be empty.")
                
                if member_email and ("@" not in member_email or "." not in member_email):
                    raise InvalidMemberEmailError("Invalid email format. Please enter a valid email address.")
            except (InvalidMemberEmailError, InvalidMemberDataError) as e:
                print(f"Error: {e}")
                continue

            try:
                member = self.member_service.update_member(member_id, member_name, member_email)
            except MemberNotFoundError as e:
                print(f"Error: {e}")
                continue

            print(f"Updated successfully. member id : {member.id} | member name : {member.name} | member email : {member.email}")
            break



    def pay_fine_menu(self) -> None:
        
        while True:

            member_id = input("Enter Member ID: ").strip()

            try:
                if not member_id:
                    raise InvalidMemberDataError("Member ID should not be empty.")
            except InvalidMemberDataError as e:
                print(f"Error: {e}")
                continue

            try:
                amount = float(input("Enter pay amount: "))
            except ValueError:
                print("Amount should be a number.")
                continue

            try:
                member = self.member_service.pay_fine(member_id,amount)
            except (MemberNotFoundError, ValueError, InvalidMemberFineError) as e:
                print(f"Error: {e}")
                continue
            
            print(f"Fine paid successfully of {member.name}")
            break



    def remove_member_menu(self) -> None:
                
        while True:

            member_id = input("Enter Member ID: ").strip()

            try:
                if len(member_id) == 0:
                    raise InvalidMemberDataError("Member ID cannot be empty.")
            except InvalidMemberDataError as e:
                print(f"Error: {e}")
                continue

            try:
                self.member_service.delete_member(member_id)
            except MemberNotFoundError as e:
                print(f"Error: {e}")
                continue

            print(f"Member with ID '{member_id}' removed successfully.")
            break


    # loan related

    def borrow_book_menu(self) -> None:

        while True:

            loan_id = input("Enter Loan ID: ").strip()
            member_id = input("Enter Member ID: ").strip()
            book_id = input("Enter Book ID: ").strip()

            try:
                if not (len(loan_id) > 0 and len(member_id) > 0 and len(book_id) > 0):
                    raise InvalidLoanDataError("Loan ID, Member ID, and Book ID cannot be empty.")
            except InvalidLoanDataError as e:
                print(f"Error: {e}")
                continue

            try:
                self.loan_service.borrow_book(loan_id, member_id, book_id)
            except (BookNotFoundError, MemberNotFoundError, BookAlreadyBorrowedError, BookLimitExceededError, InvalidMemberFineError, LoanAlreadyExistsError) as e:
                print(f"Error: {e}")
                continue

            print(f"Book with ID '{book_id}' borrowed successfully by member with ID '{member_id}'.")
            break


    
    def return_book_menu(self) -> None:

        while True:

            book_id = input("Enter Book ID: ").strip()

            try:
                if len(book_id) == 0:
                    raise InvalidLoanDataError("Book ID cannot be empty.")
            except InvalidLoanDataError as e:
                print(f"Error: {e}")
                continue

            try:
                self.loan_service.return_book(book_id)
            except LoanNotFoundError as e:
                print(f"Error: {e}")
                continue

            print(f"Book with ID '{book_id}' returned successfully.")
            break
    


    def get_loan_by_loan_id_menu(self) -> None:

        while True:

            loan_id = input("Enter Loan ID: ").strip()

            try:
                if len(loan_id) == 0:
                    raise InvalidLoanDataError("Loan ID cannot be empty.")
            except InvalidLoanDataError as e:
                print(f"Error: {e}")
                continue

            try:
                loan = self.loan_service.get_loan_by_loan_id(loan_id)
            except LoanNotFoundError as e:
                print(f"Error: {e}")
                continue

            print(f"loan id : {loan.loan_id} | book id : {loan.book_id} | member id : {loan.member_id} | borrowed at : {loan.borrowed_at} | due date : {loan.due_date} | returned at : {loan.returned_at}")
            break
    


    def get_loans_by_member_id_menu(self) -> None:

        while True:

            member_id = input("Enter Member ID: ").strip()

            try:
                if len(member_id) == 0:
                    raise InvalidLoanDataError("Member ID cannot be empty.")
            except InvalidLoanDataError as e:
                print(f"Error: {e}")
                continue

            try:
                loans = self.loan_service.get_loans_by_member_id(member_id)
            except LoanNotFoundError as e:
                print(f"Error: {e}")
                continue

            for loan in loans:
                print(f"loan id : {loan.loan_id} | book id : {loan.book_id} | member id : {loan.member_id} | borrowed at : {loan.borrowed_at} | due date : {loan.due_date} | returned at : {loan.returned_at}")
            break
    


    def get_active_loans_by_book_id(self) -> None:

        while True:

            book_id = input("Enter Book ID: ").strip()

            try:
                if len(book_id) == 0:
                    raise InvalidBookDataError("Book ID cannot be empty.")
            except InvalidBookDataError as e:
                print(f"Error: {e}")
                continue

            try:
                loan = self.loan_service.get_active_loans_by_book_id(book_id)
            except LoanNotFoundError as e:
                print(f"Error: {e}")
                continue

            print(f"Active loan for book ID '{book_id}' is {loan.loan_id}:")
            break



    def get_all_overdue_loans_menu(self) -> None:
        
        while True:

            try:
                overdue_loans = self.loan_service.get_all_overdue_loans()
            except LoanNotFoundError as e:
                print(f"Error: {e}")
                break

            for loan in overdue_loans:
                print(f"loan id : {loan.loan_id} | book id : {loan.book_id} | member id : {loan.member_id} | borrowed at : {loan.borrowed_at} | due date : {loan.due_date} | returned at : {loan.returned_at}")
            break
    
    def main_menu(self) -> None:

        while True:

            print("""
                  
                    Library Management System
                  ------------------------------

                    01. Add Book
                    02. Get Book by ID
                    03. Get Book by Title
                    04. Get Book by Author
                    05. Get Book by Year
                    06. Update Book
                    07. Remove Book
                    08. Add Member
                    09. Get Member by ID
                    10. Get Member by Name
                    11. Get Member by Email
                    12. Update Member
                    13. Pay Fine
                    14. Remove Member
                    15. Borrow Book
                    16. Return Book
                    17. Get Loan by Loan ID
                    18. Get Loans by Member ID
                    19. Get Active Loans by Book ID
                    20. Get All Overdue Loans
                    21. Exit                    
                  
                  """)
            

            choice = input("Enter your choice (1-21): ").strip()

            if choice == "1":
                self.add_book_menu()
                
            elif choice == "2":
                self.get_book_by_id_menu()

            elif choice == "3":
                self.get_book_by_title_menu()

            elif choice == "4":
                self.get_book_by_author_menu()

            elif choice == "5":
                self.get_book_by_year_menu()

            elif choice == "6":
                self.update_book_menu()

            elif choice == "7":
                self.remove_book_menu()

            elif choice == "8":
                self.add_member_menu()

            elif choice == "9":
                self.get_member_by_id_menu()
            
            elif choice == "10":
                self.get_member_by_name_menu()
            
            elif choice == "11":
                self.get_member_by_email_menu()
            
            elif choice == "12":
                self.update_member_menu()
            
            elif choice == "13":
                self.pay_fine_menu()
            
            elif choice == "14":
                self.remove_member_menu()
            
            elif choice == "15":
                self.borrow_book_menu()
            
            elif choice == "16":
                self.return_book_menu()
            
            elif choice == "17":
                self.get_loan_by_loan_id_menu()

            elif choice == "18":
                self.get_loans_by_member_id_menu()
            
            elif choice == "19":
                self.get_active_loans_by_book_id()
            
            elif choice == "20":
                self.get_all_overdue_loans_menu()
            
            elif choice == "21":
                print("Exiting the Library Management System. Goodbye!")
                break

            else:
                print("Invalid Choice.")


if __name__ == "__main__":
    app = LibraryManagementSystem()
    app.main_menu()