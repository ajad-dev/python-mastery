# Terminal Prime Number Checker

A mathematical logic tool that calculates prime numbers, emphasizing algorithmic optimization, edge-case handling, and rigorous sequential input validation.

## Project Structure
* `logic.py`: The "Math Engine". Handles edge cases (numbers <= 1) and utilizes a modulo loop to check for clean divisibility.
* `main.py`: The "UI". Runs a validation loop that explicitly separates string command interception from integer type-casting.

## Features
* **Algorithmic Optimization:** Instead of a brute-force approach that checks every number up to `N`, the `range()` is optimized to stop at `N // 2` (or the square root), drastically reducing the computational time required for large numbers.
* **Pre-emptive Interception:** Isolates the raw string input into a variable so escape commands (`'q'`) can be processed safely before triggering the `try/except` integer validation block.
* **Defensive Edge Cases:** Explicitly returns `False` for `1` and all negative numbers before the `for` loop even attempts to run, preventing mathematical errors and wasted processing time.

---

## Lessons Learned

**1. The Intercept Order of Operations**
* **The Mistake:** Writing `int(input("..."))` forces Python to cast the string before anything else happens. If the user types an exit command like `'q'`, it triggers a `ValueError` and prevents the escape logic from executing.
* **The Fix:** Input collection, escape condition checking, and type-casting must be written as three distinct sequential steps to build a resilient UI.

**2. The Exhaustion Trap (Big O Notation Primer)**
* **The Concept:** While computers are fast, inefficient loops become massive bottlenecks when processing large data sets.
* **The Lesson:** In mathematics, no whole number greater than half of `N` can perfectly divide into `N`. By setting the loop limit to `(number // 2) + 1`, the algorithm instantly becomes 50% faster without losing any accuracy.