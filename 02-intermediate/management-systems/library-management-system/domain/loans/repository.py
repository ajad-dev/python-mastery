from datetime import datetime

from .model import Loan
from abc import ABC, abstractmethod

import json
import os

class LoanRepository(ABC):

    @abstractmethod
    def create(self, loan : Loan) -> bool:
        pass

    @abstractmethod
    def read_by_loan_id(self, loan_id : str) -> Loan | None:
        pass

    @abstractmethod
    def read_active_by_book_id(self, book_id : str) -> Loan | None:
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

    def read_active_by_book_id(self, book_id: str) -> Loan | None:
            
        for loan in self.loan_repository.values():
            if loan.book_id == book_id and loan.returned_at is None:
                return loan 
                
        return None 
    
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


class JsonLoanRepository(LoanRepository):

    def __init__(self, filepath: str = "data/loans.json") -> None:
        self.filepath = filepath

        if not os.path.exists(self.filepath):
            with open(self.filepath, "w") as f:
                json.dump({}, f)

    def _load_data(self):

        with open(self.filepath, "r") as f:
            raw_dict = json.load(f)

        loans = {}
        for loan_id, loan_data in raw_dict.items():
            loans[loan_id] = Loan.from_dict(loan_data)
        
        return loans

    def _save_data(self, loans : dict[str, Loan]):

        with open(self.filepath, "w") as f:
            raw_dict = {loan_id : loan_data.to_dict() for loan_id, loan_data in loans.items()}
            json.dump(raw_dict, f, indent=4)

    def create(self, loan : Loan) -> bool:

        loans = self._load_data()

        if loan.loan_id in loans:
            return False

        loans[loan.loan_id] = loan
        self._save_data(loans)
        return True        

    def read_by_loan_id(self, loan_id : str) -> Loan | None:
        
        loans = self._load_data()

        if loan_id not in loans:
            return None

        return loans[loan_id]

    def read_active_by_book_id(self, book_id : str) -> Loan | None:
        loans = self._load_data()

        for loan in loans.values():
            # 1. Use dot notation. 2. Check if it is active!
            if book_id == loan.book_id and loan.returned_at is None:
                return loan

        return None

    def read_active_by_member_id(self, member_id : str) -> list[Loan]:
        loans = self._load_data()

        active_loans = []
        for loan in loans.values():
            # 1. Use dot notation. 2. Check if it is active!
            if member_id == loan.member_id and loan.returned_at is None:
                active_loans.append(loan)
                
        return active_loans
        
    def read_by_member_id(self, member_id : str) -> list[Loan]:
        loans = self._load_data()

        loans_list = []
        for loan in loans.values():
            if member_id == loan.member_id: # <-- Dot notation!
                loans_list.append(loan)
        
        return loans_list
        
    def read_all_overdue_loans(self) -> list[Loan]:
        loans = self._load_data()

        loans_list = []
        for loan in loans.values():
            # 1. Dot notation. 2. Must be active to be overdue!
            if loan.returned_at is None and loan.due_date < datetime.now():
                loans_list.append(loan)
        
        return loans_list

    def update(self, loan : Loan) -> bool:
        
        loans = self._load_data()

        if loan.loan_id not in loans:
            return False

        loans[loan.loan_id] = loan
        self._save_data(loans)
        return True