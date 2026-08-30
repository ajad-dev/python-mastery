db: dict[str, list] = {}


def add_expense(category: str, amount: float) -> None:

    if category not in db:
        db[category] = []

    db[category].append(amount)

def get_total() -> float:
    sum_expense = 0

    for category in db.values():
        sum_expense += sum(category)

    return sum_expense

def get_category_total(category: str) -> float:

    if category not in db:
        return 0.0

    return sum(db[category])

