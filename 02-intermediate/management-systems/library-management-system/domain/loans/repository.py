from datetime import datetime

from model import Loan
from abc import ABC, abstractmethod


class LoanRepository(ABC):

    @abstractmethod
    def create(self, loan : Loan) -> bool:
        pass

    @abstractmethod
    def read_by_loan_id(self, loan_id : str) -> Loan | None:
        pass

    @abstractmethod
    def read_active_by_book_id(self, book_id : str) -> list[Loan]:
        pass

    @abstractmethod
    def read_active_by_member_id(self, member_id : str) -> list[Loan]:
        pass  

    @abstractmethod
    def read_by_member_id(self, member_id : str) -> list[Loan]:
        pass

    @abstractmethod
    def read_all_overdue_loans(self) -> list[Loan]:
        pass

    @abstractmethod
    def update(self, loan : Loan) -> bool:
        pass


class InMemoryLoanRepository(LoanRepository):

    def __init__(self):
        self.loan_repository : dict[str,Loan] = {}

    def create(self, loan: Loan) -> bool:

        if loan.loan_id in self.loan_repository:
            return False

        self.loan_repository[loan.loan_id] = loan
        return True

    def read_by_loan_id(self, loan_id: str) -> Loan | None:

        if loan_id not in self.loan_repository:
            return None

        return self.loan_repository[loan_id]

    def read_active_by_book_id(self, book_id: str) -> list[Loan]:

        active_loans = []

        for loan in self.loan_repository.values():
            if loan.book_id == book_id and loan.returned_at is None:
                active_loans.append(loan)

        return active_loans
    
        def read_active_by_member_id(self, member_id: str) -> list[Loan]:
            active_loans = []

            for loan in self.loan_repository.values():
                if loan.member_id == member_id and loan.returned_at is None:
                    active_loans.append(loan)

        return active_loans
    
    def read_by_member_id(self, member_id: str) -> list[Loan]:

        loans = []

        for loan in self.loan_repository.values():
            if loan.member_id == member_id:
                loans.append(loan)
        return loans

    def read_all_overdue_loans(self) -> list[Loan]:

        loans = []

        for loan in self.loan_repository.values():
            if loan.returned_at is None and datetime.now() > loan.due_date:
                loans.append(loan)

        return loans

    def update(self, loan: Loan) -> bool:

        if loan.loan_id not in self.loan_repository:
            return False

        self.loan_repository[loan.loan_id] = loan
        return True