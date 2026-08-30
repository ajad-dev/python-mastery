import logic

while True:

    print("""

        1. Add Candidate
        2. Cast Vote
        3. View Results
        4. View Winner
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

            name: str = input("Enter candidate name: ")

            if name:
                break
            else:
                print("Candidate name should not be empty")
                continue

        logic.add_candidate(name)

    elif int_choice == 2:

        while True:

            name: str = input("Enter candidate name: ")

            if name:
                break
            else:
                print("Candidate name should not be empty")
                continue

        result: bool = logic.cast_vote(name)

        if result:
            print("Vote Casted")
        else:
            print("Candidate N/A")

    elif int_choice == 3:

        candidates = logic.get_results()

        if candidates:
            for name, votes in candidates.items():
                print(f"{name} has {votes} votes")
        else:
            print("No Candidates.")

    elif int_choice == 4:

        winners: list[str] = logic.get_winner()

        for winner in winners:
            print(winner)

    else:
        print("Invalid Choice.")
