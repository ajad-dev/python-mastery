# Terminal BMI Calculator

A modular, pure Python terminal application that calculates Body Mass Index and categorizes the result. Built to practice handling floating-point numbers, continuous logic bounds, and strict data typing.

## Project Structure
* `logic.py`: The "Brain". Handles the mathematical BMI formula and the categorization logic.
* `main.py`: The "Mouth". Manages the `while True` input loops, converts strings to floats, and validates physical constraints (preventing negative weights/heights).

## Features
* **Float-Safe Logic:** Uses continuous mathematical bounds to categorize BMI without edge-case gaps.
* **API-Ready Returns:** The logic cleanly passes formatted strings and floats back to the main UI.
* **Physical Validation:** Explicitly checks for impossible physical measurements (like negative weight or zero height) before processing logic.

---

## What I got wrong

**1. The Float Gap (Logic Bug)**
* **The Mistake:** I initially set my BMI categories using exact decimal boundaries: `18.5 <= score <= 24.9` and `25 <= score <= 29.9`. 
* **The Problem:** This created a gap. If a user had a calculated BMI of exactly `24.95`, it failed both checks and defaulted to the completely wrong category.
* **The Fix:** When dealing with continuous numbers (floats), I must use strict `<` and `>=` operators. Changing the logic to `18.5 <= score < 25` and `25 <= score < 30` perfectly closed the gap.

**2. The Truthiness Trap (Input Bug)**
* **The Mistake:** To prevent a user from entering a weight of zero, I used the condition `if not weight:`.
* **The Problem:** In Python, `not 0.0` is True (which catches the zero), but a negative number like `-5` is considered "truthy". My validation let negative weights pass right through to the math function.
* **The Fix:** Instead of checking for Python's concept of "truthiness", I must check the actual mathematical bounds: `if weight <= 0:`.

**3. Type Shadowing (Static Typing Bug)**
* **The Mistake:** I declared `height : str = input(...)` and then immediately overwrote it on the next line with `height : float = float(height)`.
* **The Problem:** While Python allows this at runtime, it completely breaks static type checkers (like `mypy`, which is used heavily in frameworks like FastAPI) because the variable's core type mutates mid-script. 
* **The Fix:** Never overwrite a typed variable with a different type. Use a temporary variable for the raw string (e.g., `raw_height`) and save the final converted number to the strongly typed variable (`height: float`).