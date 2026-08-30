# Terminal Tic-Tac-Toe

A state-driven game engine utilizing dictionary mapping and coordinate tuples to track board state and evaluate mathematical win conditions.

## Project Structure
* `logic.py`: The "Engine". Maps a 1-9 grid to a dictionary, tracks player state, and evaluates current board configurations against a hardcoded list of winning coordinate tuples.
* `main.py`: The "UI". Manages the active turn loop, handles user input validation, and swaps player states upon successful state mutations.

## Features
* **Grid Mapping:** Utilizes a dictionary integer-to-string mapping to manage the board, allowing for direct `O(1)` state lookups rather than iterating through nested lists.
* **Pre-calculated Win States:** Bypasses complex multi-directional grid scanning by hardcoding the 8 possible win combinations into a list of tuples, allowing for instant evaluations.
* **Immutable Turn Locking:** The UI layer evaluates boolean flags from the engine to prevent turn progression when a player attempts to overwrite an occupied space.

---

## Lessons Learned

**1. Data-Driven Rules**
* **The Concept:** Game rules should be expressed as data structures rather than complex conditional logic.
* **The Lesson:** Instead of writing massive `if/elif` chains to check every row, column, and diagonal, storing the winning coordinate combinations in a list of tuples `[(1,2,3), (4,5,6)...]` allows the engine to evaluate complex rules using a simple `for` loop.

**2. State Swapping**
* **The Concept:** Turn-based systems require controlled variable mutation.
* **The Lesson:** Swapping the `current_player` variable must happen at the very end of the loop, and only if the engine successfully validates and records the move. If the move is invalid, the `continue` statement bypasses the swap, forcing the same player to try again.
