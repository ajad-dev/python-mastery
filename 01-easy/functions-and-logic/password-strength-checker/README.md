# Terminal Password Strength Checker

A pure Python auditing tool that evaluates strings against standardized security requirements, returning both a quantitative score and qualitative feedback using highly optimized boolean evaluations.

## Project Structure
* `logic.py`: The "Auditor". Uses generator expressions and Python's built-in `any()` function to efficiently check strings for specific character types without requiring manual iteration loops.
* `main.py`: The "UI". Runs a continuous testing loop, safely intercepts exit commands, and dynamically iterates through the feedback dictionary to provide specific, actionable advice to the user.

## Features
* **Complex Data Returns:** Instead of returning a simple `True/False` boolean, the logic engine returns a packaged dictionary (`{"score": int, "feedback": list}`) containing both the final grade and the exact reasons for failure.
* **The `any()` Function:** Utilizes Python's native `any()` function paired with generator expressions to cleanly evaluate if *at least one* character in a string meets a specific condition (e.g., `.isupper()`, `.isdigit()`).

---

## Lessons Learned

**1. Iterative Auditing vs. Absolute Auditing**
* **The Concept:** Standard string methods like `password.isupper()` return `False` unless the *entire* string is uppercase.
* **The Fix:** To check if *a single character* meets a condition, the string must be evaluated character-by-character. Using `any(char.isupper() for char in string)` compresses this logic into a single, highly readable line.

**2. Truthiness in Generators**
* **The Concept:** When checking against a list of punctuation, writing `any(char for char in password if char in string.punctuation)` works because Python evaluates non-empty strings as `True`.
* **The Fix:** For cleaner, standard boolean evaluations, writing it as `any(char in string.punctuation for char in password)` directly yields a strict `True/False` result, matching the behavior of methods like `.isdigit()`.