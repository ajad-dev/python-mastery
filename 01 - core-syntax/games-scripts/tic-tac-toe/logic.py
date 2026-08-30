board: dict[int, str] = {i: " " for i in range(1, 10)}

def reset_board() -> None:

    for pos in board:
         board[pos] = " "

def get_board_display() -> str:
    return f"""

               {board[1]} {board[2]} {board[3]}
               {board[4]} {board[5]} {board[6]}
               {board[7]} {board[8]} {board[9]}

            """

def make_move(position: int, player: str) -> bool:
        if board[position] != " ":
             return False

        board[position] = player
        return True

def get_winner() -> str:

    win_combos: list[tuple[int, int, int]] = [
            (1, 2, 3), (4, 5, 6), (7, 8, 9),
            (1, 4, 7), (2, 5, 8), (3, 6, 9),
            (1, 5, 9), (3, 5, 7)
        ]

    for combo in win_combos:
        a, b, c = combo
        if board[a] == board[b] == board[c] and board[a] != " ":
             return board[a]

    if " " not in board.values():
         return "DRAW"

    return "ACTIVE"
