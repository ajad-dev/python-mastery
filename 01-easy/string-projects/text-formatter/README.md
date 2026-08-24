# Terminal Text Formatter

A dynamic string manipulation engine that sanitizes input and forces text into standardized programmatic casings, featuring customizable interval-based transformations.

## Project Structure
* `logic.py`: The "Formatting Engine". Routes data through standard string methods (`.upper()`, `.lower()`, `.title()`) and uses mathematical iteration to generate custom "Mocking" casings based on user parameters.
* `main.py`: The "UI". Employs a robust loop architecture to validate integer casting, boundary constraints, and string emptiness before authorizing the logic engine to execute.

## Features
* **Advanced Snake Case:** Bypasses simple string replacement (`.replace(" ", "_")`) by combining `.split()` and `"_".join()`, ensuring that accidental multiple spaces in the input do not result in multiple sequential underscores in the output.
* **Dynamic Modulo Iteration:** Replaces manual increment tracking with the Modulo operator (`%`) inside an `enumerate()` loop to identify exact interval matches cleanly and mathematically.
* **Memory-Efficient Boundaries:** Validates user menu choices using native mathematical chaining (`1 <= style <= 6`) rather than generating physical lists in memory for `in` checks.

---

## Lessons Learned

**1. The Modulo Operator (`%`)**
* **The Concept:** Finding every Nth item in a sequence (e.g., every 3rd letter) usually requires building and updating a tracking variable.
* **The Lesson:** Modulo returns the remainder of division. Checking `if index % N == 0` is the industry standard for executing repeating cyclical logic without maintaining secondary tracking state.

**2. Baseline Contrast in Formatting**
* **The Concept:** When applying a specific casing format (like Capitalizing every other letter), the original casing of the input data can destroy the intended visual effect if it clashes with the logic.
* **The Lesson:** Always force the input string to a known baseline (like `.lower()`) before applying alternating transformations to guarantee visual contrast.
