import copy


class Transaction:

    def __init__(self, db: dict) -> None:
        self.original_db = db

    def __enter__(self) -> dict:
        self.working_db = copy.deepcopy(self.original_db)
        return self.working_db

    def __exit__(self, exc_type, exc_val, exc_tb) -> None:

        if exc_type is None:
            self.original_db.clear()
            self.original_db.update(self.working_db)
