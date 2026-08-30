import logic

score = 0

vault = logic.fetcher()

for quiz_data in vault:
    print(quiz_data["question"])
    print("Options are.....")

    for option in quiz_data['options']:
        print(f"{option} - {quiz_data['options'][option]}")

    while True:

        user_answer = input("Enter Your Choice : ").upper().strip()

        if user_answer not in quiz_data['options']:
            print("Your choice does not match with any valid options")
            continue

        break

    result = logic.grader(user_answer,quiz_data['answer'])

    if not result:
        print(f"Wrong. correct answer is {quiz_data['answer']}")
    else:
        print("Correct")
        score += 1


print(f"Your score is {score} / {len(logic.vault)}")