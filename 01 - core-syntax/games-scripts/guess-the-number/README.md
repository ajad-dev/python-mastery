# Terminal Guess the Number

A classic logic game built purely in Python to practice state management (counters), conditional routing, and random generation.

## Project Structure
* `logic.py`: The "Brain". Uses the `random` module to generate a secret integer and handles the boolean logic to evaluate the player's guesses.
* `main.py`: The "Mouth". Runs the persistent game loop, strictly validates user inputs to ensure they are bounded integers, and acts as the scorekeeper.

## Features
* **Stateless Generation:** Deliberately isolates the `secret_number` generation outside of the main loop to prevent the answer from shifting during gameplay.
* **Persistent Accumulators:** Utilizes an `attempts` variable initialized at the top level of the application to track state across multiple iterations of the `while True` loop.
* **Robust Validation:** Combines `try/except` type-casting with mathematical bounds checking to prevent application crashes from invalid user inputs.

---

## Lessons Learned

**1. The Stagnant State Trap**
* **The Concept:** If a variable needs to remain constant throughout a process (like the secret number), it must be declared *before* the loop begins.
* **The Mistake to Avoid:** Placing `random.randint()` inside the `while True` loop would generate a brand new secret number every single time the user guessed, making the game mathematically impossible to win. 

**2. State Accumulators**
* **The Concept:** Variables like `attempts += 1` act as memory for the application. By defining `attempts = 0` outside the loop, the loop is able to safely modify that memory over time without resetting it.