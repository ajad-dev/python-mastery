# Terminal Unit Converter

A highly scalable conversion engine that utilizes dictionary mapping and a Base Unit Architecture to calculate values without relying on hardcoded `if/elif` routing.

## Project Structure
* `logic.py`: The "Routing Engine". Contains a state dictionary (`vault`) mapping all units to a single base unit (meters), and a universal two-step mathematical function to handle all possible conversion combinations.
* `main.py`: The "UI". Dynamically displays available units by extracting keys from the logic dictionary, strictly validates user inputs, and handles case-insensitive string matching.

## Features
* **Base Unit Architecture:** Completely eliminates the need for $N^2$ conversion formulas. By converting the input to a standard base (meters) first, and then converting from the base to the target unit, the engine scales infinitely with zero changes to the core math.
* **Dynamic Menus:** The UI reads `logic.vault.keys()` to generate its menu, ensuring that if new units are added to the database, the UI updates automatically without requiring hardcoded text changes.
* **Domain Validation:** Employs explicit checks (`if unit not in vault:`) to prevent fatal `KeyError` crashes if a user requests an unsupported conversion.

---

## Lessons Learned

**1. Scalability and the "Base Unit" Trick**
* **The Concept:** If you have 10 different units, writing direct conversions between all of them requires 90 different formulas.
* **The Lesson:** By routing all 10 units through a single "Base Unit" (like meters), you only need 10 conversion rates stored in a dictionary. The math shrinks to two lines of code (`value * from_rate / to_rate`), creating a pristine, infinitely scalable logic engine.

**2. Flow Control vs. Exceptions**
* **The Concept:** Exceptions (`raise ValueError`) are designed to pass error states between different scopes (e.g., from a Class method to a main UI loop). 
* **The Lesson:** Raising an exception inside a `try` block only to instantly catch it in an `except` block directly below it is an anti-pattern. Standard `if/else` statements combined with `continue` are mathematically lighter and cleaner for localized flow control.