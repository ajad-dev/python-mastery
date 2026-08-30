# Terminal Temperature Converter

A scientific routing application designed to convert floating-point data between Celsius, Fahrenheit, and Kelvin while strictly adhering to the physical limits of Absolute Zero.

## Project Structure
* `logic.py`: The "Physics Engine". Contains discrete conversion formulas and enforces scientific validation by raising `ValueError` exceptions if calculations attempt to drop below Absolute Zero.
* `main.py`: The "UI". Employs a DRY (Don't Repeat Yourself) helper function to abstract the input validation loop, cleanly casting strings to floats before routing the data to the appropriate mathematical engine.

## Features
* **DRY Architecture:** Instead of writing redundant `try/except` float validation blocks for every menu option, the UI utilizes a single `input_value(value_name)` helper function to dynamically generate prompts and return clean data.
* **Scientific Boundary Enforcement:** The logic engine actively prevents mathematical impossibilities by hard-blocking inputs below -273.15 C, -459.67 F, or 0 K.
* **Contextual Data Returns:** Conversion functions return a dictionary containing both the original unit and the converted unit, allowing the UI to construct highly readable output strings rather than just printing floating numbers.

---

## Lessons Learned

**1. The "DRY" Principle (Don't Repeat Yourself)**
* **The Concept:** If the exact same block of code (like a validation loop) is written more than once, it introduces massive potential for bugs and makes the codebase harder to maintain.
* **The Lesson:** Abstracting repetitive logic into a single, dynamically driven helper function keeps the main application flow clean and readable.

**2. The Copy-Paste Trap**
* **The Concept:** Duplicating code blocks to save time often leads to ghost bugs where variable names or error strings are not properly updated for their new context.
* **The Lesson:** When writing discrete functions for similar tasks (like 4 different temperature conversions), strict attention must be paid to updating the inner logic and error handling to match the new function signature.