# Terminal Anagram Checker

A classic computer science algorithmic challenge solved using a custom "Destructive String Matching" approach, handling whitespace sanitization and case-insensitivity.

## Project Structure
* `logic.py`: The "Engine". Sanitizes input strings and utilizes an iterative destruction sequence to verify 1:1 character parity between two datasets.
* `main.py`: The "UI". Employs a robust validation loop to ensure both input variables are populated before dispatching them to the logic engine.

## Features
* **Iterative Destruction:** Bypasses standard dictionary-counting methods by iterating through the first string and selectively deleting matched characters from the second string using `replace(char, "", 1)`.
* **Aggressive Sanitization:** Chains `.strip()`, `.replace(" ", "")`, and `.lower()` to ensure that phrases (like "Dirty room") can be accurately compared to single words (like "Dormitory") without false-negative casing or spacing collisions.
* **Early Exit Optimization:** Compares the mathematical lengths of both sanitized strings immediately. If the lengths do not match, the engine returns `False` instantly, preventing wasted computational loops.

---

## Lessons Learned

**1. String Immutability**
* **The Concept:** In Python, string objects cannot be modified in place.
* **The Lesson:** Calling a method like `.replace()` returns a brand-new string. To actually update the data state, the returned string must be explicitly reassigned to a variable (`text = text.replace(...)`).

**2. Direct String Iteration**
* **The Concept:** Extracting characters from a string does not require casting the string into a list.
* **The Lesson:** Strings are inherently iterable in Python. Using `.split()` on a spaceless string returns a single-item array, breaking character-level iteration. Using `for char in string:` is the native, highly optimized way to read characters sequentially.
