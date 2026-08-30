
import logic

current_player = "X"

while True:

    print(logic.get_board_display())

    try:
        pos = int(input("Choose a position between 1-9: "))
    except ValueError:
        print("Position should be a integer.")
        continue

    if not 1 <= pos <= 9:
        print("Position should be between 1 - 9.")
        continue

    is_success: bool = logic.make_move(pos, current_player)

    if not is_success:
        print("Position not valid.")
        continue


    status: str = logic.get_winner()
    if  status == "X":
        print("X WON!")
        break
    elif status == "O":
        print("O WON!")
        break
    elif status == "DRAW":
        print("DRAW")
        break
    else:
        print("GAME IS STILL ACTIVE")

    if current_player == "X":
        current_player = "O"
    else:
        current_player = "X"



