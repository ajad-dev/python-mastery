import string

def is_palindrome(raw_string : str) -> bool:

    char_list = []

    for char in raw_string.strip():

        if char not in string.punctuation + " ":
            char_list.append(char.lower())


    user_string = "".join(char_list)
    char_list.reverse()
    reversed_string = "".join(char_list)

    return user_string == reversed_string