import logic

while True:

    user_input = input("Enter the email or 'q' to quit : ")

    if user_input == "q":
        break

    result = logic.validate_email(user_input)

    print(result["message"])
