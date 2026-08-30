from typing import Literal

import logic

while True:

    secret_word = input("Enter a Secret Word to start the game: ")

    if not secret_word:
        print("Secret Word can't be empty.")
        continue
    else:
        logic.start_game(secret_word)
        break


while True:

    game_status: Literal['WIN', "LOST", "ACTIVE"] = logic.game_status()

    print(f"""
        Masked Word - {logic.get_masked_word()}
        Game Status - {game_status}
        """)

    if game_status == "WIN" or game_status == "LOST":
        break

    letter: str = input("Guess a Letter: ").lower()

    if not letter:
        print("guess can't be empty.")
        continue

    result: int = logic.guess(letter)
    print(f"""
        Lives Left - {result}
        """)
