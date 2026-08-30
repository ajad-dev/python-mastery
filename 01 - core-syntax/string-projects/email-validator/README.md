# Terminal Email Validator

A strict data-sanitization engine that relies on pure Python string manipulation to evaluate user input against standard email formatting rules.

## Project Structure
* `logic.py`: The "Auditor". Slices strings, checks character counts, and verifies domain formatting, returning explicit error dictionaries when rules are violated.
* `main.py`: The "UI". Runs a continuous testing loop, capturing user input and displaying contextual feedback based on the exact reason the validation failed.

## Features
* **String Slicing:** Uses the `.split("@")` method to physically divide the string into a prefix and a domain, ensuring that subsequent rule checks (like verifying dot placement) only apply to the relevant half of the data.
* **Truthiness Evaluation:** Utilizes the `.count()` method in a boolean context (`if email.count(" "):`) to cleanly intercept invalid formatting like hidden spaces.
* **Contextual Error Returns:** Instead of returning a generic `False` boolean, the engine returns a dictionary containing a specific message, allowing the UI to coach the user on how to correct their input.

---

## Lessons Learned

**1. Sequential Data Filtering**
* **The Concept:** When auditing complex data, the order of the checks matters.
* **The Lesson:** By checking for the exact `@` count first, the engine guarantees that the subsequent `.split("@")` method will result in exactly two pieces, preventing index errors further down the logic tree.

**2. Manual Slicing vs. Regular Expressions**
* **The Concept:** While this project uses pure Python string methods to evaluate data, the industry standard for string pattern matching is RegEx.
* **The Lesson:** Manually slicing strings builds core logical problem-solving skills, but identifying standard patterns (like emails or phone numbers) in production codebases is often compressed into single-line evaluations using Python's built-in `re` module.