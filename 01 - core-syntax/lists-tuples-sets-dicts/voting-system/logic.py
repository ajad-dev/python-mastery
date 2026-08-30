db: dict[str, int] = {}

def add_candidate(name: str) -> None:

    if name not in db:
        db[name] = 0

def cast_vote(name: str) -> bool:

    if name not in db:
        return False

    db[name] += 1
    return True

def get_results() -> dict[str, int]:
    return db

def get_winner() -> list[str]:

    if not db:
        return []

    top_score: int = max(db.values())

    return [k for k, v in db.items() if v == top_score]
