import logic

secret_number : int = logic.secret_number_generator()
attempts : int = 0

while True:

    try:
        user_guess = int(input("Guess the number : "))
    except ValueError:
        print("number should be a integer")
        continue

    if not 1 <= user_guess <= 100:
        print("number should be in between 1 and 100")
        continue

    attempts += 1

    result = logic.evaluator(user_guess, secret_number)

    print(f"""
            attempt number {attempts} - {result}
            """)

    if result == "correct":
        print("YOU WON.... CONGRATULATIONS!!!")
        print(f"You took {attempts} attempts to win.")
        break