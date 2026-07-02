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