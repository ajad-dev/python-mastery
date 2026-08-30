# Terminal Quiz Data Manager

A state management engine utilizing nested dictionaries and tuples to store, validate, and retrieve immutable multiple-choice datasets.

## Project Structure
* `logic.py`: The "State Manager". Initializes an in-memory dictionary database where string prompts act as keys, and tuples store both the available options and the correct answer.
* `main.py`: The "UI". Employs `while True` validation loops, processes comma-separated string inputs into lists, casts them to immutable tuples, and routes them to the state manager.

## Features
* **Immutable Options:** Utilizes Python Tuples for the multiple-choice options, enforcing strict immutability at the data-structure level once a question is registered.
* **Strict Answer Validation:** Validates that the provided correct answer actually exists within the options tuple (`if answer not in options`) before saving, preventing impossible quiz states.
* **Null Fallbacks:** The `get_question_data` function returns `None` when a key is missing, allowing the UI to handle the missing data gracefully rather than triggering a fatal `KeyError`.

---

## Lessons Learned

**1. Iterable Casting vs. String Splitting**
* **The Concept:** Passing a string directly into `tuple()` iterates over the string's characters, not its words.
* **The Lesson:** To convert comma-separated user input into a tuple of distinct words, the string must first be broken into a list using `.split(",")` before being passed to `tuple()`.

**2. Tuple Architecture**
* **The Concept:** Tuples are immutable data structures.
* **The Lesson:** When designing systems where data should absolutely not change after creation (like historical records, coordinates, or test configurations), Tuples provide architectural security that Lists cannot offer.
