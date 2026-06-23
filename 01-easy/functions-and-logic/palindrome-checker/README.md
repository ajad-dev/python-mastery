# Terminal Palindrome Checker

A pure Python script that evaluates strings to determine if they read the same forwards and backwards, heavily emphasizing string sanitization, generator expressions, and Python's built-in slicing mechanics.

## Project Structure
* `logic.py`: The "Brain". Cleans user input of all spaces and punctuation, standardizes the casing, and compares the string against a reversed slice of itself.
* `main.py`: The "UI". Runs a continuous testing loop that safely intercepts exit commands before type-casting or evaluating the data.

## Features
* **Alphanumeric Filtering:** Uses Python's built-in `.isalnum()` string method to aggressively strip out spaces, commas, apostrophes, and other punctuation without requiring external modules or manual character lists.
* **Instant Reversal:** Utilizes Python's advanced string slicing syntax (`[::-1]`) to reverse strings in memory, completely bypassing the need for manual `for` loops or list `.reverse()` methods.
* **Generator Compression:** Uses a memory-efficient generator expression inside a `"".join()` method to clean and rebuild the string in a single line of code.

---

## Lessons Learned

**1. The `isalnum()` Method**
* **The Concept:** Data sanitization often requires removing unpredictable user formatting.
* **The Lesson:** Instead of trying to define everything a string *shouldn't* have (like importing a massive list of punctuation), it is much faster to define what a string *should* have using `.isalnum()`, which strictly allows only letters and numbers.

**2. String Slicing (`[::-1]`)**
* **The Concept:** Strings in Python are just arrays of characters, meaning they can be sliced and stepped through using bracket notation `[start:stop:step]`.
* **The Lesson:** Passing a step of `-1` forces Python to read the array backwards, providing a highly optimized, one-line method for reversing strings.