db = {
    "roster": set(),
    "records": {
        #date : set(names),
        #date : set(names),
        ...
    }
}

def add_to_roster(name: str) -> None:

    db["roster"].add(name)

def mark_present(date: str, name: str) -> None:

    if date not in db["records"]:
        db["records"][date] = set()

    db["records"][date].add(name)

def get_attendance_count(name: str) -> int:

    count = 0
    for students in db["records"].values():
        if name in students:
            count += 1

    return count

def get_absent_students(date: str) -> set:

    daily_attendance: set = db["records"].get(date, set())
    return db["roster"] - daily_attendance
