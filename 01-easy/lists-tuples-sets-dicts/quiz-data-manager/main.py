import logic

while True:

    print("""

            1. Add Question
            2. View All Questions
            3. Get Question Data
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

            question: str = input("Enter Question: ")

            if question:
                break
            else:
                print("Question should not be empty")
                continue

        while True:

            options: tuple[str, ...] = tuple(input("Enter Options (sepereted by a comma): ").split(","))

            if options:
                break
            else:
                print("Options should not be empty")
                continue

        while True:

            answer: str = input("Enter Answer: ")

            if answer:
                break
            else:
                print("Answer should not be empty")
                continue



        result: bool = logic.add_question(question, options, answer)

        if result:
            print("Succses.")
        else:
            print("Unsuccses.")

    elif int_choice == 2:

        questions: list[str]  = logic.get_all_prompts()

        if questions:

            for q in questions:
                print(q)

        else:
            print("No questions availabe")

    elif int_choice == 3:

        while True:

            question: str = input("Enter Question: ")

            if question:
                break
            else:
                print("Question should not be empty")
                continue

        quiz_data = logic.get_question_data(question)

        if quiz_data is None:
            print("No quiz data available")
        else:
            print(quiz_data)

    else:
        print("Invalid Choice")


