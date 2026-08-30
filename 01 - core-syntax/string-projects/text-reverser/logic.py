def full_reverse(string : str) -> dict[str,str]:

    return {"before" : f"{string}",
            "after" : f"{string[::-1]}"}


def word_reverse(string : str) -> dict[str,str]:

    words = string.split(" ")

    words.reverse()

    output = " ".join(words)

    return {"before" : f"{string}",
            "after" : f"{output}"}


def reverse_each_word(string: str) -> dict[str,str]:

    words = string.split(" ")
    output = ""

    reversed_words = [word[::-1] for word in words]

    output = " ".join(reversed_words)

    return {"before" : f"{string}",
            "after" : f"{output}"}