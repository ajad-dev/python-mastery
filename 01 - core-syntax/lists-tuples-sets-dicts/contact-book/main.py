import logic

while True:

    print("""
    
        Choose Your Operation 
    -----------------------------
    
        1 - Add Contact
        2 - Search Contact        
        3 - View All Contacts        
        4 - Update Phone Number
        5 - Update Email        
        6 - Delete Contact
        q - Quit    
        
    -----------------------------
    
        """)

    choice = input("Enter Your Choice : ")

    if choice == "1":

        logic.add_contact(
            input("Enter your name : "),
            input("Enter your phone number : "),
            input("Enter your email : ")
        )

    elif choice == "2":

        contact : dict[str,str] = logic.search_by_name(
            input("Enter your name : ")
        )

        if contact is None:
            continue

        print(f"phone number - {contact['phone']} | email - {contact['email']}")

    elif choice == "3":

        contact_book : dict[str,str] = logic.view_all_contacts()

        for name, data in contact_book.items():
            print(name)
            print(f"phone number - {data['phone']}")
            print(f"email - {data['email']}")

    elif choice == "4":

        logic.update_phone(
            input("Enter your name : "),
            input("Enter your new phone number : "),
        )

    elif choice == "5":

        logic.update_email(
            input("Enter your name : "),
            input("Enter your new email : "),
        )

    elif choice == "6":

        logic.delete_contact(
            input("Enter your name : ")
        )

    elif choice == "q":

        break

    else:
        print("Invalid Choice")