import logic

while True:

    print("""

        1. Uppercase
        2. Lowercase
        3. Title Case
        4. Snake Case
        5. Mock Uppercase
        6. Mock Lowercase

    """)

    choice: str = input("Enter Your Choice ('q' to quit): ")

    if choice == "q":
        break

    text: str = input("Enter Your Text: ").strip()

    if not text:
        print("Text Cannot be Empty.")
        continue

    try:
        style = int(choice)
    except ValueError:
        print("choice should be a integer.")
        continue

    if not (1 <= style <= 6):
        print("Invalid Choice.")
        continue

    number = None
    if style == 5 or style == 6:
        while True:
            try:
                number = int(input("Enter the number: "))
            except ValueError:
                print("Number should be a integer")
                continue

            if number <= 0:
                print("Number should be a positive number")
                continue

            elif number > len(text):
                print("Number should be lower then the text length")
                continue

            else:
                break


    result = logic.format_text(
        text=text,
        style=style,
        number=number
    )

    print(result)
