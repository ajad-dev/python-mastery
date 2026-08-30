import random
import string


def generate_username(
    no_of_usernames : int,

    uppercase : bool,
    number_of_uppercase : int,
    can_repeat_uppercase : bool,

    lowercase : bool,
    number_of_lowercase : int,
    can_repeat_lowercase : bool,

    special: bool,
    number_of_special : int,
    can_repeat_special : bool,

    digits: bool,
    number_of_digits: int,
    can_repeat_digits: bool
):

    usernames = []

    for i in range(no_of_usernames):

        full_char_list = []

        if uppercase:

            if can_repeat_uppercase:
                uppercase_char_list = random.choices(
                    string.ascii_uppercase,
                    k=number_of_uppercase
                )
            else:
                uppercase_char_list = random.sample(
                    string.ascii_uppercase,
                    k=number_of_uppercase
                )

            full_char_list += uppercase_char_list

        if lowercase:

            if can_repeat_lowercase:
                lowercase_char_list = random.choices(
                    string.ascii_lowercase,
                    k=number_of_lowercase
                )
            else:
                lowercase_char_list = random.sample(
                    string.ascii_lowercase,
                    k=number_of_lowercase
                )

            full_char_list += lowercase_char_list

        if special:

            if can_repeat_special:
                special_char_list = random.choices(
                    string.punctuation.replace("-", ""),
                    k=number_of_special
                )
            else:
                special_char_list = random.sample(
                    string.punctuation.replace("-", ""),
                    k=number_of_special
                )

            full_char_list += special_char_list

        if digits:

            if can_repeat_digits:
                digit_list = random.choices(
                    string.digits,
                    k=number_of_digits
                )
            else:
                digit_list = random.sample(
                    string.digits,
                    k=number_of_digits
                )

            full_char_list += digit_list

        random.shuffle(full_char_list)

        username = "".join(full_char_list)
        usernames.append(username)

    return usernames