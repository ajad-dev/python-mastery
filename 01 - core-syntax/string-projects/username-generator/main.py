import logic

while True:

    # -- Number of Usernames -- #
    try:
        no_of_usernames = int(input("Enter no. of usernames: "))
    except ValueError:
        print("no. of usernames should be a positive integer")
        continue

    if no_of_usernames <= 0:
        print("no. of usernames should be a positive integer")
        continue


    # -- Uppercase -- #
    uppercase = input("Add uppercase (y/n): ") == "y"

    if uppercase:
        try:
            number_of_uppercase = int(input("Enter number of uppercase letters: "))
        except ValueError:
            print("number of uppercase letters should be a positive integer")
            continue

        if 0 < number_of_uppercase <= 26:
            print("number of uppercase letters should be a positive integer from 0 to 26")
            continue

        can_repeat_uppercase = input("Can repeat (y/n): ") == "y"

    else:
        number_of_uppercase = None
        can_repeat_uppercase = None


    # -- Lowercase -- #
    lowercase = input("Add lowercase (y/n): ") == "y"

    if lowercase:
        try:
            number_of_lowercase = int(input("Enter number of lowercase letters: "))
        except ValueError:
            print("number of lowercase letters should be a positive integer")
            continue

        if 0 < number_of_lowercase <= 26:
            print("number of lowercase letters should be a positive integer from 0 to 26")
            continue

        can_repeat_lowercase = input("Can repeat (y/n): ") == "y"

    else:
        number_of_lowercase = None
        can_repeat_lowercase = None


    # -- Special -- #
    special = input("Add special (y/n): ") == "y"

    if special:
        try:
            number_of_special = int(input("Enter number of special letters: "))
        except ValueError:
            print("number of special letters should be a positive integer")
            continue

        if 0 < number_of_special <= 10:
            print("number of special letters should be a positive integer from 0 to 10")
            continue

        can_repeat_special = input("Can repeat (y/n): ") == "y"

    else:
        number_of_special = None
        can_repeat_special = None


    # -- Digits -- #
    digits = input("Add digits (y/n): ") == "y"

    if digits:

        try:
            number_of_digits = int(input("Enter number of digits: "))
        except ValueError:
            print("number of digits should be a positive integer")
            continue

        if 0 < number_of_digits <= 10:
            print("number of digits should be a positive integer from 0 to 9")
            continue

        can_repeat_digits = input("Can repeat (y/n): ") == "y"

    else:
        number_of_digits = None
        can_repeat_digits = None

    results = logic.generate_username(
        no_of_usernames,
        uppercase,
        number_of_uppercase,
        can_repeat_uppercase,
        lowercase,
        number_of_lowercase,
        can_repeat_lowercase,
        special,
        number_of_special,
        can_repeat_special,
        digits,
        number_of_digits,
        can_repeat_digits
    )

    for result in results:
        print(result)
    break