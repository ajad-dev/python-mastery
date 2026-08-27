import logic


while True:

    print("""

        1. Add expense
        2. Get total
        3. Get category total
        q. Quit

""")

    choice: str = input("Enter Your Choice: ")

    if choice == "q":
            break

    try:
        int_choice = int(choice)
    except ValueError:
        print("Choice should be a integer")
        continue

    if int_choice == 1:

        while True:

            category: str = input("Enter Category: ").lower()

            if not category:
                    print("Category should not be empty.")
                    continue
            else:
                    break

        while True:

            try:
                amount: float = float(input("Enter Amount: "))
            except ValueError:
                    print("Amount should be a number")
                    continue
            else:
                 break


        logic.add_expense(category, amount)

    elif int_choice == 2:

         result: float = logic.get_total()
         print(f"Total is {result:.2f}")

    elif int_choice == 3:

        while True:

            category: str = input("Enter Category: ").lower()

            if not category:
                print("Category should not be empty.")
                continue
            else:
                break

        result = logic.get_category_total(category)
        print(f"Total of {category} category is {result:.2f}")

    else:
         print("Invalid Choice.")
