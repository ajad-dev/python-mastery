# Terminal Username Generator (Advanced)

A highly configurable string generation engine built with an API-first mindset, allowing users to strictly define the character types, limits, and duplication rules for their generated outputs.

## Project Structure
* `logic.py`: The "Generation Engine". Acts as a parameterized endpoint, receiving extensive boolean and integer arguments to build, populate, shuffle, and yield randomized strings.
* `main.py`: The "UI". Employs a dynamic decision tree that only prompts users for integer counts and duplication rules if they explicitly opt into that specific character type.

## Features
* **Population vs. Sample:** Utilizes `random.choices` for strings that allow character duplication (replacement), and `random.sample` for strict, unique character extraction (no replacement).
* **In-Place Cryptographic Shuffling:** Leverages `random.shuffle()` to scramble the final array before joining it into a string, completely removing predictable pattern structures (e.g., all uppercase letters appearing first).
* **Safe Variable Nullification:** Dynamically assigns `None` to parameter variables in the UI layer when a user opts out of a feature, preventing undefined variable crashes when passing data to the engine.

---

## Lessons Learned

**1. API-First Parameterization**
* **The Concept:** A function should not rely on terminal inputs inside itself; it should expect all configurations to be passed as arguments.
* **The Lesson:** By extracting all inputs into `main.py` and passing them as 13 distinct arguments, the `generate_username` function is decoupled from the terminal. It could easily be plugged into a FastAPI web route tomorrow without changing a single line of logic.

**2. Chained Comparison Logic**
* **The Concept:** Mathematical boundary checks must use the correct boolean operators to evaluate properly.
* **The Lesson:** Writing `26 < x <= 0` forces an `and` evaluation, which is mathematically impossible and will never trigger. Boundary trapping requires an `or` evaluation (`x <= 0 or x > 26`) to successfully catch outliers on both ends of the spectrum.