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