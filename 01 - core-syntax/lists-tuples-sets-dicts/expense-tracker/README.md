# Terminal Expense Tracker

A state management engine utilizing dictionaries mapped to lists to track, categorize, and aggregate financial data.

## Project Structure
* `logic.py`: The "Engine". Initializes a dictionary database, safely initializes missing keys, and aggregates values using Python's native `sum()` function.
* `main.py`: The "UI". Employs isolated `while True` validation loops to sanitize string inputs, cast numeric inputs to floats, and format the output strings to standard currency displays.

## Features
* **Safe Key Initialization:** Checks if a dictionary key exists before attempting to append to its list, preventing fatal `KeyError` crashes on new data entry.
* **Mathematical Type Safety:** Bypasses string-based error messages in mathematical functions, instead returning `0.0` for missing categories to guarantee downstream mathematical operations do not crash from type mismatches.
* **Data Normalization:** Enforces `.lower()` on all category string inputs at the UI layer to prevent duplicate, fragmented database keys caused by user casing variations.
* **Currency Formatting:** Implements the `:.2f` f-string modifier to ensure all floating-point outputs are strictly formatted to two decimal places.

---

## Lessons Learned

**1. Dictionary List Appending**
* **The Concept:** You cannot append data to a list inside a dictionary if the dictionary key does not exist yet.
* **The Lesson:** Always check `if key not in db:` and initialize an empty list `db[key] = []` before running `.append()`.

**2. Type-Consistent Returns**
* **The Concept:** A function designed to return a number should never return a string.
* **The Lesson:** If a function calculates a total, but the requested data is missing, returning an error string (e.g., "Not found") introduces a fatal vulnerability. If the system attempts to add that result to another number, it triggers a `TypeError`. Returning a mathematical zero (`0.0`) is the standard architectural fallback.
