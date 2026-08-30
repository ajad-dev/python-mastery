# Simple Terminal Calculator

A modular, pure Python terminal calculator built with a focus on type hinting, exception handling, and separating business logic from user interfaces.

## Project Structure
This project is broken into two distinct files to practice separation of concerns (preparing for API frameworks like FastAPI):
* `operations.py`: The "Brain". Contains pure math functions. It handles zero UI, strictly accepts numbers, and returns formatted dictionaries.
* `main.py`: The "Mouth". Handles the terminal loop, user input, validation, and error catching.

## Features
* **Modular Logic:** Math functions are isolated from the terminal script.
* **API-Style Returns:** Operations return data structured as dictionaries (e.g., `{"operation": "addition", "result": "10"}`).
* **Strict Type Hinting:** All functions use type hints (`-> int`, `-> dict[str, str]`).
* **Unbreakable Validation:** Traps users in a `while True` loop until valid integers are provided.

---

## What I got wrong

The `validated_value_input()` function—specifically, looping input validation with `try/except/else`.

I initially tried to catch `ZeroDivisionError` on the `int(input(...))` line. This is fundamentally wrong because that error only fires during an actual mathematical division, not when converting a string "0" to an integer. Because of this misunderstanding, bad input crashed the program, and a `0` silently passed through validation untouched.

**The Fix:** Instead of relying on Python's built-in math errors during the input phase, I raised a custom `ValueError` manually when my specific business rule failed (`value == 0` during a division operation). 

By raising it manually, the error funnels neatly into the exact same `except ValueError as e:` block that handles Python's native type-conversion errors (like typing letters instead of numbers). 

```python
# The corrected validation shape
while True:
    try:
        value = int(input(...))
        if division and value == 0:
            raise ValueError("The divider cannot be 0")
    except ValueError as e:
        print(e)
    else:
        return value
```