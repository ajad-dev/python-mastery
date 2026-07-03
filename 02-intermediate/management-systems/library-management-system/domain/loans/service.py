from datetime import datetime
from domain.loans.repository import LoanRepository
from .model import Loan
from domain.books.service import BookService
from domain.members.service import MemberService
from core.exceptions import LoanAlreadyExistsError, BookAlreadyBorrowedError, InvalidMemberFineError, BookLimitExceededError, LoanNotFoundError

class LoanService:

    def __init__(self, 
                 loan_repository: LoanRepository, 
                 book_service: BookService, 
                 member_service: MemberService):
                 
        self.loan_repository = loan_repository
        
        self.book_service = book_service
        self.member_service = member_service


    def borrow_book(self, loan_id : str, member_id : str, book_id : str):

        self.book_service.get_by_id(book_id)
        member = self.member_service.get_member_by_id(member_id)

        if member.unpaid_fines > 0:
            raise InvalidMemberFineError(f"Member with ID {member_id} has unpaid fines.")
        
        if self.loan_repository.read_active_by_book_id(book_id) is not None:
            raise BookAlreadyBorrowedError(f"Book with ID {book_id} is already borrowed.")
        
        active_loans = self.loan_repository.read_active_by_member_id(member_id)
        
        if len(active_loans) >= 3:
            raise BookLimitExceededError(f"Member with ID {member_id} has already borrowed 03 books.")
        
        for loan in active_loans:  

            if loan.due_date < datetime.now():
                raise InvalidMemberFineError(f"Member with ID {member_id} has overdue books and cannot borrow new ones.")
        
        loan = Loan(loan_id, member_id, book_id)
        create = self.loan_repository.create(loan)

        if not create:
            raise LoanAlreadyExistsError(f"Loan with ID {loan_id} already exists.")
        
        return loan

    def return_book(self, book_id : str):

        loan = self.loan_repository.read_active_by_book_id(book_id)

        if loan is None:
            raise LoanNotFoundError(f"A loan with Book ID {book_id} does not exist.")
        
        loan.returned_at = datetime.now()
        self.loan_repository.update(loan)
        return loan        

    def get_loan_by_loan_id(self, loan_id : str):

        loan = self.loan_repository.read_by_loan_id(loan_id)

        if loan is None:
            raise LoanNotFoundError(f"Loan with ID {loan_id} not found.")
        
        return loan

    def get_loans_by_member_id(self, member_id : str):

        loans = self.loan_repository.read_by_member_id(member_id)

        if not loans:
            raise LoanNotFoundError(f"No loans found for Member ID {member_id}.")
        
        return loans


    def get_active_loans_by_book_id(self, book_id : str):

        loans = self.loan_repository.read_active_by_book_id(book_id)

        if loans is None:
            raise LoanNotFoundError(f"No active loans found for Book ID {book_id}.")
        
        return loans

    def get_all_overdue_loans(self):

        loans = self.loan_repository.read_all_overdue_loans()

        if not loans:
            raise LoanNotFoundError("No overdue loans found.")
        
        return loans