from typing import Literal

game_state = {
    "secret_word": "",
    "guessed": set(),
    "lives": 6
    }

def start_game(word: str) -> None:
    game_state["secret_word"] = word.lower()
    game_state["guessed"] = set()
    game_state["lives"] = 6

def get_masked_word() -> str:

    massked_word = ""
    for char in game_state["secret_word"]:
        if char in game_state["guessed"]:
            massked_word += f"{char} "
        else:
            massked_word += "_ "

    return massked_word

def get_lives():
    return game_state["lives"]


def guess(letter: str) -> int:

    game_state["guessed"].add(letter)

    if letter not in game_state["secret_word"]:
        game_state["lives"] -= 1

    return game_state["lives"]

def game_status() -> Literal['WIN', 'ACTIVE', 'LOST']:

    word_set = set(game_state["secret_word"])
    is_win: bool = word_set.issubset(game_state["guessed"])

    if is_win and get_lives() != 0:
        status = "WIN"
    elif get_lives() > 0:
        status = "ACTIVE"
    else:
        status = "LOST"

    return status
