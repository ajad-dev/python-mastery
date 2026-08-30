import random
import string


def generate_password(
        no_of_chars : int,
        use_upper : bool,
        use_numbers : bool,
        use_symbols : bool
                    ) -> dict[str, str | int]:

    chars = string.ascii_lowercase

    if use_upper:
        chars += string.ascii_uppercase

    if use_numbers:
        chars += string.digits

    if use_symbols:
        chars += string.punctuation

    password = ''.join((random.choice(chars) for _ in range(no_of_chars)))

    return {
        "password" : password,
        "length" : no_of_chars
    }


