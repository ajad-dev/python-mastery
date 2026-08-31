dirty_data = [
    {
        "id": " 001 ",
        "name": "alIce",
        "age": "25",
        "email": "ALICE@EXAMPLE.COM",
        "tags": ["admin", "user", "admin"],
    },
    {
        "id": "002",
        "name": "BOB",
        "age": "N/A",
        "email": "bob@test.com",
        "tags": ["user"],
    },
    {
        "id": "003",
        "name": "charlie",
        "age": "30",
        "email": "  ",
        "tags": ["guest"]
    },
    {
        "id": "004",
        "name": "dave",
        "age": "40",
        "email": "dave@example.com",
        "tags": ["admin"],
    },
]

def get_valid_emails(data: list[dict]) -> list[str]:
    return [info["email"].lower() for info in data if info["email"].strip() != ""]

def get_unique_tags(data: list[dict]) -> set[str]:
    return {tag for info in data for tag in info["tags"]}

def map_valid_users(data: list[dict]) -> dict[str, str]:
    return {info["id"].strip() : info["name"].strip().title() for info in data if info["age"].isdigit()}
