import logic

while True:

    raw_string = input("Enter a string (or 'q' to quit): ")

    if raw_string == "q":
        break

    result = logic.is_palindrome(raw_string)

    if result:
        print("Yes it is a palindrome.")
    else:
        print("No it is not a palindrome.")