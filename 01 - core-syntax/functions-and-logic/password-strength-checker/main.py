import logic

while True:

    choice = input("Enter Your password (or 'q' to quit) : ")

    if choice == "q":
        break

    result = logic.password_validater(choice)

    print(f"score - {result['score']}")
    for feedback in result['feedback']:
        print(feedback)