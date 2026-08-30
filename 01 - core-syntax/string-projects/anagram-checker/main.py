import logic

while True:

    choice: bool = input("Do you wish to proceed? (y/n):") == "y"

    if not choice:
        print("GoodBye.")
        break

    word_01: str = input("Enter word 01: ")

    if not word_01:
        print("Word 01 should not be empty.")
        continue

    word_02: str = input("Enter word 02: ")

    if not word_02:
        print("Word 02 should not be empty.")
        continue

    result: bool = logic.is_anagram(word_01, word_02)

    if result:
        print("YES! This is a anagram.")
    else:
        print("NO! This is not a anagram.")
