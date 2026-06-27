from model import Loan

from abc import ABC, abstractmethod


class LoanRepository(ABC):

    @abstractmethod
    def create(self, loan : Loan) -> None:
        pass

    @abstractmethod
    def read_by_loan_id(self, loan_id : str) -> Loan | None:
        pass

    @abstractmethod
    def read_by_book_id(self, book_id : str) -> Loan | None:
        pass

    @abstractmethod
    def read_by_member_id(self, member_id : str) -> list[Loan] | None:
        pass

    @abstractmethod
    def read_all_overdue_loans(self) -> list[Loan] | None:
        pass

    @abstractmethod
    def update(self, loan : Loan) -> None:
        pass
