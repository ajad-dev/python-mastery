# Terminal Hangman

A state-driven game engine utilizing nested dictionaries and set mathematics to manage dynamic game loops, evaluate win/loss conditions, and mask strings.

## Project Structure
* `logic.py`: The "Game Engine". Initializes a dictionary to hold the central state (secret word, guessed letters, lives count). Uses `issubset()` to mathematically calculate win conditions independently of the UI.
* `main.py`: The "UI". Runs a continuous `while True` loop that queries the engine for the current game state (`Literal['WIN', 'ACTIVE', 'LOST']`) and renders the results to the terminal.

## Features
* **Separation of Concerns:** The UI layer is completely ignorant of the rules of Hangman. It only passes strings and prints exactly what the engine tells it to. All business logic (lives deduction, win calculation, string masking) is isolated in the engine.
* **Instant Deduplication & Validation:** By storing guessed letters in a Python Set rather than a List, the engine naturally prevents duplicate guesses from cluttering the data structure.
* **Subset Mathematical Evaluation:** Bypasses complex string iteration for win conditions by converting the secret word into a Set and using `word_set.issubset(guessed_set)` to mathematically prove if the player has uncovered every required letter.
* **Strict Type Hinting:** Utilizes `typing.Literal` to rigidly define the output strings of the state function, ensuring the UI routing cannot break due to arbitrary string changes in the engine.

---

## Lessons Learned

**1. Separation of Concerns**
* **The Concept:** A user interface should never calculate business logic or game rules.
* **The Lesson:** If the UI calculates the win condition based on the presence of a specific character (like an underscore `_`), changing the mask character in the engine instantly breaks the UI. The engine must determine the state and pass a strict flag (`WIN`, `LOST`) to the UI.

**2. Set Mathematics for Game Logic**
* **The Concept:** Sets are optimized for comparisons.
* **The Lesson:** Checking if a player has guessed all the letters in a word is mathematically identical to checking if the set of the word's characters is a complete subset of the set of guessed characters. `set1.issubset(set2)` is vastly more efficient than writing nested `for` loops.
