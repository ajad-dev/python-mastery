# Terminal Leap Year Checker

A lightweight logic application designed to practice the modulo operator (`%`), sequential boolean logic, and rigorous input validation.

## Project Structure
* `logic.py`: The "Brain". Evaluates integer inputs against the three Gregorian calendar leap year rules using strict nested conditional statements.
* `main.py`: The "UI". Runs a continuous validation loop, safely intercepting exit commands and type-casting integers before routing them to the logic engine.

## Features
* **Modulo Mathematics:** Uses the `%` operator to determine perfect divisibility without floating-point remainders.
* **State Mutation:** Initializes a default boolean state (`status = False`) and selectively mutates it based on progressing layers of logical checks.
* **Pre-emptive Interception:** Checks for the `'q'` string command *before* the `try/except` integer block, preventing artificial `ValueError` crashes during the exit sequence.

---

## Lessons Learned

**1. The Order of Operations Trap**
* **The Concept:** When checking multiple cascading rules, the order in which the rules are evaluated completely changes the outcome.
* **The Lesson:** If the `year % 4 == 0` rule simply returned `True` immediately, years like 1900 would bypass the 100-year exception entirely. Nesting the checks ensures the broad rule is filtered through the specific exceptions before returning a final answer.

**2. Option A (Nested) vs. Option B (Flat)**
* **Nested:** Using `if` statements inside of `if` statements is highly readable and logically safe.
* **Flat:** The exact same logic can be written as `return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)`. This demonstrates how compound boolean operators can condense complex decision trees into a single mathematical expression.