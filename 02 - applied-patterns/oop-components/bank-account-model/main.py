import logic

while True:

    user_name: str = input("enter your name : ")
    initial_deposit_in_str : str = input("enter the initial deposit amount : ")

    try:
        initial_deposit_in_float : float = float(initial_deposit_in_str)
    except ValueError:
        print("initial deposit amount should be a number")
        continue

    if initial_deposit_in_float <= 0:
        print("initial deposit amount should be positive")
        continue

    try:
        account: logic.BankAccount = logic.BankAccount(user_name,
                                                        initial_deposit_in_float)
    except logic.InvalidNameError as e:
        print(e)
        continue
    except logic.InvalidBalanceError as e:
        print(e)
        continue

    break

while True:

    print("""
    
        Choose a option from below
        --------------------------
            1. Deposit
            2. Withdraw
            3. View Balance
            q. Quit
        --------------------------
        
        """)

    choice : str = input("enter your choice : ")

    if choice == "1":

        while True:

            try:
                amount: float = float(input("enter your amount : "))
            except ValueError:
                print("withdraw amount should be a number")
                continue

            try:
                result = account.deposit(amount)
                print(result)
            except logic.InvalidBalanceError as e:
                print(e)
                continue

            break


    elif choice == "2":

        while True:

            try:
                amount: float = float(input("enter your amount : "))
            except ValueError:
                print("withdraw amount should be a number")
                continue

            try:
                result = account.withdraw(amount)
                print(result)
            except logic.InvalidBalanceError as e:
                print(e)
                continue

            break

    elif choice == "3":

        result = account.get_statement()

        print(result)

    elif choice == "q":

        break

    else:
        print("invalid menu choice, please try again.")