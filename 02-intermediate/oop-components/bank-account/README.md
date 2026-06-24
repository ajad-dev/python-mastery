# Terminal Bank Account (OOP)

A secure, terminal-based banking application that introduces Object-Oriented Programming (OOP). This project physically separates the User Interface (UI) from the Business Logic by utilizing Classes, State Mutation, and Custom Exception handling.

## Project Structure
* `logic.py`: The "Vault". Defines the `BankAccount` class blueprint, managing its own internal state (`self.balance`) and strictly enforcing business rules by raising custom errors.
* `main.py`: The "UI". Instantiates the class object, manages the `while True` application loops, casts string inputs into floats, and catches business logic errors gracefully without crashing the application.

## Features
* **Custom Exceptions:** Implements custom error classes (`InvalidNameError`, `InvalidBalanceError`) inheriting from Python's base `ValueError` to provide highly specific, readable tracebacks.
* **Two-Layer Validation:** Separates type-checking (UI Layer) from business-rule checking (Logic Layer). The UI ensures inputs are numbers, while the Class ensures those numbers don't violate banking rules (like negative deposits or overdrafts).
* **Optimized Control Flow:** Uses chained `elif` statements instead of stacked `if` blocks for menu routing, saving computational cycles and allowing for a definitive `else` fallback to catch invalid menu selections.

---

## Lessons Learned

**1. Object-Oriented State (`self`)**
* **The Concept:** Unlike procedural functions where variables exist temporarily, Classes create living objects that remember their data (State) across multiple function calls.
* **The Application:** By assigning variables to `self` (e.g., `self.balance`), the object encapsulates its own data, ensuring that `deposit` and `withdraw` methods are continually updating the exact same persistent memory location.

**2. The Infinite Money Glitch (Negative State Mutation)**
* **The Concept:** Mathematical logic checks must account for negative inputs.
* **The Lesson:** An overdraft check like `if amount > balance` fails to catch malicious inputs like `-500`. Because subtracting a negative number effectively performs addition, the `withdraw` method must explicitly block negative values to prevent users from bypassing security checks and artificially inflating their balance.

**3. Command-Query Separation & Implicit `None`**
* **The Concept:** If a method performs an action but lacks a specific `return` statement, Python implicitly returns `None`. 
* **The Lesson:** Assigning a variable to a method call (`result = account.deposit(100)`) will result in `None` unless the method is explicitly programmed to return data. Best practice separates Commands (changing state) from Queries (reading state).