# Terminal Quiz Game

A pure Python terminal application designed to practice sequential data iteration, dynamic input validation, and nested dictionary structures. 

## Project Structure
* `logic.py`: The "Brain". Acts as a database storing questions, options, and answers in a list of nested dictionaries, and provides a grading engine.
* `main.py`: The "Game Host". Uses a `for` loop to iterate sequentially through the database, presenting questions, validating multiple-choice inputs, and maintaining a persistent score state.

## Features
* **Nested Data Architecture:** Uses a `list[dict]` structure where the "options" key contains a nested dictionary, mirroring real-world JSON API responses.
* **Dynamic Input Validation:** Evaluates user choices against the specific keys of the current question (`user_answer not in quiz_data['options']`) rather than a hardcoded string of letters, allowing the game to effortlessly scale to questions with 2, 4, or 10 choices.
* **Sanitized Grading:** Employs defensive programming (`.upper().strip()`) to ensure user input exactly matches the case and formatting of the stored database answers before grading.

---

## Lessons Learned

**1. Dictionary Iteration & Variable Types**
* **The Mistake:** When writing `for option in quiz_data['options']:`, I incorrectly assumed `option` contained the entire dictionary or the value. Attempting to write `option['A']` crashed the program because iterating through a dictionary in Python defaults to yielding only the *string keys* ("A", "B", "C").
* **The Fix:** To access the value, the key must be passed back into the parent dictionary: `quiz_data['options'][option]`.

**2. Hardcoded UI vs. Dynamic Scalability**
* **The Mistake:** Attempting to force the UI to print a rigid string like `print(f"A - {val} \nB - {val} \nC - {val}")`. If the database ever added a "D" option, the code would completely ignore it.
* **The Fix:** By placing a dynamic print statement (`print(f"{option} - {value}")`) inside the iteration loop, the UI automatically scales to accommodate any number of dictionary keys without requiring code rewrites.

**3. Sequential Iteration vs. Conditionals (The Double Engine Trap)**
* **The Concept:** A `while` loop requires a manual condition to stop (like a countdown). A `for` loop automatically iterates over a collection and stops when the collection ends.
* **The Lesson:** Wrapping a `for` loop inside a `while` countdown loop is redundant. If the goal is to show every item in a list exactly once, a single `for item in list:` is the only loop required.

**4. Direct Boolean Returns**
* **The Concept:** The statement `A == B` inherently evaluates to a boolean value.
* **The Fix:** Instead of writing `if A == B: return True else: return False`, the entire grading engine can be simplified to `return A == B`.