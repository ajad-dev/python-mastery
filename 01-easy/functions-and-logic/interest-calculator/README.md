# Terminal Interest Calculator

A modular, pure Python financial calculator built to practice branching UI logic (routers), dynamic type casting, and the mathematical differences between iterative and exponential scaling.

## Project Structure
* `logic.py`: The "Brain". Contains two distinct financial engines—one for Simple Interest, and an optimized exponential equation for Compound Interest.
* `main.py`: The "Mouth". Acts as a traffic router, presenting a main menu to the user, collecting the appropriate parameters based on their choice, and formatting the raw floats into two-decimal currency.

## Features
* **Dynamic Validation:** Uses a single `while True` loop that accepts a Python type constructor (like `int` or `float`) as an argument, allowing one function to safely cast both whole numbers (years) and decimals (money/rates).
* **Currency Formatting:** Intercepts the raw floating-point math returned by the logic engine and strictly formats it to two decimal places (e.g., `$1050.54`) using Python's `:.2f` f-string mechanic.
* **Mathematical Optimization:** Calculates compound interest using the algebraic exponential formula (`**`) instead of iterating through time with a `while` loop, ensuring instant calculation regardless of the timeline size.

---

## Lessons Learned

**1. Code Reusability (Passing Types as Arguments)**
* **The Concept:** Instead of building a `validate_integer()` function and a `validate_float()` function, I passed the target type itself as a parameter (`conversion: type[int | float]`).
* **The Win:** Inside the `try` block, the input is dynamically cast using `conversion(input(...))`. This cut the validation code exactly in half and made the system significantly easier to maintain.

**2. Exponentiation vs. Iteration (Making Code Scale)**
* **The Mistake:** I initially built the compound interest engine using a `while` loop, telling the computer to manually calculate the growth for every single "tick" of time. 
* **The Problem:** While logically correct, this approach does not scale. If a user compounded interest daily for 50 years, the server would have to run 18,250 loops for a single user.
* **The Fix:** I replaced the entire `while` loop with the standard financial mathematical formula ($A = P(1 + r/n)^{nt}$) translated into Python using the exponentiation operator (`**`). This instantly computes the exact same result in a single mathematical step.

**3. The Money Trap (Float Precision)**
* **The Problem:** Computers calculate floats imperfectly, often returning numbers like `1050.5400000000002`, which is unacceptable for a financial application.
* **The Fix:** The UI layer (`main.py`) must intercept these raw numbers and format them for humans before printing. Iterating through the result dictionary and applying `f"{value:.2f}"` guarantees clean, professional currency outputs.