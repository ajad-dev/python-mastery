# Terminal Grade Calculator

A modular, pure Python terminal application designed to practice state management (data accumulation), dynamic `while` loops, and multi-stage input validation.

## Project Structure
* `logic.py`: The "Brain". Contains functions to sum a list of integers, calculate the average, and determine the final letter grade.
* `main.py`: The "Mouth". Manages an infinite loop to collect an unknown amount of grades, validates them, and safely passes the accumulated list to the logic file.

## Features
* **Dynamic Accumulation:** Can handle 1 grade or 1,000 grades without changing the code.
* **Multi-Stage Validation:** Inputs must survive three checks: not being the exit command, being a valid integer, and falling within the 0-100 range.
* **Empty State Protection:** Explicitly checks if data was actually collected before attempting mathematical operations, preventing division-by-zero crashes.

---

## What I got wrong

**1. The Amnesia Bug (State Management)**
* **The Mistake:** I initially placed the empty list creation (`marks: list[int] = []`) *inside* the `while True` loop.
* **The Problem:** Every time the loop restarted to ask for a new grade, it executed that line again, completely wiping out the previous grades and creating a brand new empty list. 
* **The Fix:** Variables that need to accumulate or persist data over time (the "vault") must be initialized *outside* and *above* the loop.

**2. The Empty Vault (ZeroDivision Prevention)**
* **The Concept:** When allowing a user to break a loop with a command like "d", there is a risk they type it immediately before providing any data. 
* **The Fix:** Always verify that a collection actually has data inside it (using `if marks:`) before passing it to mathematical functions. Passing an empty list to an average calculator will result in a fatal `ZeroDivisionError` because the length of the list is 0.

**3. Redundant Control Flow**
* **The Mistake:** I initially placed `continue` statements at the very bottom of my `if/else` bounds check. 
* **The Lesson:** While `continue` is highly useful for skipping the rest of a loop early (like when catching a `ValueError`), it is completely redundant at the very end of a loop. Python naturally loops back to the top when it hits the bottom of the block. Removing them keeps the code cleaner.