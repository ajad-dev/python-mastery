class InvalidNameError(ValueError):
    pass


class InvalidBalanceError(ValueError):
    pass

class BankAccount:

    def __init__(
            self,
            owner_name: str,
            starting_balance: float
    ) -> None:

        if not owner_name.strip():
            raise InvalidNameError("Invalid name.")

        if starting_balance < 0:
            raise InvalidBalanceError("Starting balance cannot be negative.")

        self.name: str = owner_name.strip()
        self.balance: float = starting_balance


    def get_statement(self):
        return f"account {self.name} has a balance of ${self.balance:.2f}"


    def deposit(self, amount : float):

        if amount < 0:
            raise InvalidBalanceError("deposit amount should be a positive amount.")

        self.balance += amount
        return self.get_statement()


    def withdraw(self, amount : float):

        if amount > self.balance:
            raise InvalidBalanceError("withdraw amount should be lower than account balance")

        if amount <= 0:
            raise InvalidBalanceError("withdraw amount should be a positive amount.")

        self.balance -= amount
        return self.get_statement()