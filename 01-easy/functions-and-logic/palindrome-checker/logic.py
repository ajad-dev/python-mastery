def is_palindrome(raw_string : str) -> bool:

    clean_string = "".join([char.lower() for char in raw_string if char.isalnum()])

    return clean_string == clean_string[::-1]