contact_book: dict[str, dict[str, str]] = {}

def add_contact(
        name : str,
        phone : str,
        email : str
        ) -> None:

    clean_name = name.lower().strip()
    clean_phone = phone.strip()
    clean_email = email.strip().lower()

    if clean_name in contact_book:
        print(f"{clean_name} already available")
        return

    if len(clean_name) <= 0:
        print("Invalid name length.")
        return

    if len(clean_phone) < 9:
        print("Invalid phone number length.")
        return

    if "@" not in clean_email.strip():
        print("Invalid email")
        return

    contact_book[clean_name]  =  {"phone" : clean_phone, "email" : clean_email}

    print(f"{clean_name} added successfully.")
    return

def search_by_name(
        name : str
        ) -> None | dict[str,str]:

    clean_name = name.lower().strip()

    if clean_name not in contact_book:
        print(f"{name} not available")
        return None

    return contact_book[clean_name]

def view_all_contacts():

    return contact_book

def update_phone(
        name : str,
        new_phone : str
                ) -> None:

    clean_name = name.lower().strip()
    clean_phone = new_phone.strip()

    if clean_name not in contact_book:
        print(f"{clean_name} not available")
        return

    if len(clean_phone) < 9:
        print("Invalid phone number length.")
        return

    contact_book[clean_name]["phone"] = clean_phone
    print(f"Phone number of {clean_name} updated")
    return

def update_email(
        name: str,
        new_email: str
                ) -> None:

    clean_name = name.lower().strip()
    clean_email = new_email.strip().lower()

    if clean_name not in contact_book:
        print(f"{clean_name} not available")
        return

    if "@" not in clean_email:
        print("Invalid email")
        return

    contact_book[clean_name]["email"] = clean_email
    print(f"Email number of {clean_name} updated")
    return


def delete_contact(
                name: str,
                    ) -> None:

    clean_name = name.lower().strip()

    if clean_name not in contact_book:
        print(f"{name} not available")
        return

    del contact_book[clean_name]
    print(f"contact {clean_name} deleted successfully")
    return