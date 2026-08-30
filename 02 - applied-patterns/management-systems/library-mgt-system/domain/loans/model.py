from datetime import datetime, timedelta

class Loan:
    LOAN_PERIOD_DAYS = 14

    def __init__(self,
                loan_id : str,
                book_id : str,
                member_id : str) -> None:

        self.loan_id : str = loan_id
        self.book_id : str = book_id
        self.member_id : str = member_id

        self.borrowed_at : datetime = datetime.now()
        self.due_date : datetime = self.borrowed_at + timedelta(days=self.LOAN_PERIOD_DAYS)
        self.returned_at : datetime | None = None

    
    def to_dict(self):
        return {
            "loan_id": self.loan_id,
            "book_id": self.book_id,
            "member_id": self.member_id,
            "borrowed_at": self.borrowed_at.isoformat(),
            "due_date": self.due_date.isoformat(),
            "returned_at": self.returned_at.isoformat() if self.returned_at else None,
        }


    @classmethod
    def from_dict(cls, data: dict):

        loan = cls(
            loan_id=data["loan_id"],
            book_id=data["book_id"],
            member_id=data["member_id"]
        )
        
        loan.borrowed_at = datetime.fromisoformat(data["borrowed_at"])
        loan.due_date = datetime.fromisoformat(data["due_date"])
        
        if data["returned_at"]:
            loan.returned_at = datetime.fromisoformat(data["returned_at"])
            
        return loan