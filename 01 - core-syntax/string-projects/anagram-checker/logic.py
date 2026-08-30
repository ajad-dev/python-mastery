def is_anagram(word1: str, word2: str) -> bool:

    cleaned_word1: str = word1.strip().replace(" ", "").lower()
    cleaned_word2: str = word2.strip().replace(" ", "").lower()

    if len(cleaned_word1) != len(cleaned_word2):
        return False

    for char in cleaned_word1:
        if char in cleaned_word2:
            cleaned_word2 = cleaned_word2.replace(char, "", 1)
        else:
            return False

    return True
