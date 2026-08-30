import logic

while True:

    print("""

        1. Encrypt
        2. Decrypt
        q. Quit

        """)


    choice: str = input("Enter choice: ")

    if choice == "q":
        break

    try:
        choice_int = int(choice)
    except ValueError:
        print("Choice must be a integer.")
        continue

    text: str = input("Enter your text: ")

    if not text:
        print("Text cannot be empty")
        continue

    try:
        shift = int(input("Enter the shift"))
    except ValueError:
        print("Shift must be a integer.")
        continue


    if choice_int == 1:
        result: str = logic.encrypt(
            text,
            shift
        )

        print(result)
        continue

    elif choice_int == 2:
        result: str = logic.decrypt(
            text,
            shift
        )

        print(result)
        continue

    else:
        print("Invalid Choice.")
        continue
