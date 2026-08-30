
def analyze_text(text: str):

    total_words = len(text.split())

    total_unique_words = len(set(text.split()))

    total_chars_with_spaces = len(text)

    total_chars_without_spaces = len(text.replace(" ", ""))

    return {"total words" : total_words,
            "total unique words" : total_unique_words,
            "total characters with spaces" : total_chars_with_spaces,
            "total characters without spaces" : total_chars_without_spaces}
