# Terminal Contact Book

A pure Python terminal application designed to simulate real-world database architecture. It implements full CRUD (Create, Read, Update, Delete) operations using nested dictionaries and heavily emphasizes defensive programming and data sanitization.

## Project Structure
* `logic.py`: The "Brain" and "Vault". Manages a nested dictionary state and handles all data manipulation, validation, and error checking.
* `main.py`: The "Mouth". A Master Router that presents a unified UI menu, collects specific inputs based on the chosen operation, and safely prints returned dictionary data.

## Features
* **CRUD Architecture:** Fully implements the four foundational operations of persistent storage (Create, Read, Update, Delete).
* **Defensive Data Sanitization:** Intercepts user input and standardizes it (`.lower().strip()`) before it ever touches the dictionary, preventing duplicate entries and case-sensitivity crashes.
* **Safe Dictionary Traversal:** Uses `.items()` to efficiently unpack nested keys and values, and implements `None` checks to prevent fatal `TypeError` crashes when searching for non-existent data.

---

## Lessons Learned

**1. Data Architecture (Dictionaries vs. Lists)**
* **The Concept:** Storing people as a list of dictionaries (`[{"name": "John"}, {"name": "John"}]`) allows for duplicate names, but requires slow `for` loops to search and delete. Storing them as a nested dictionary (`{"john": {"phone": "123"}}`) provides instant lookups but prevents duplicate names. 
* **The Lesson:** Real-world databases solve this by using the dictionary format for speed, but assigning a unique "Primary Key" (like an ID number) instead of using the person's name. For this project, dictionary keys acted as strict unique identifiers.

**2. The "Phantom Key" Crash**
* **The Mistake:** Checking if a sanitized name exists (`if name.lower() in vault:`), but then attempting to return the raw, unsanitized name (`return vault[name]`).
* **The Fix:** Inputs must be sanitized into a clean variable *immediately* at the top of a function, and that single clean variable must be used for all subsequent lookups, assignments, and deletions.

**3. The Dictionary Iteration Trap**
* **The Mistake:** Using a standard `for item in dictionary:` loop on a nested dictionary only iterates through the top-level string keys, destroying access to the inner data.
* **The Fix:** Using `for key, value in dictionary.items():` extracts both the identifier and the nested payload simultaneously, allowing the UI to format the data without crashing.

**4. The Void Bug (Returning vs. Printing)**
* **The Concept:** When a logic file `returns` data, the UI file must explicitly capture that data into a variable and `print` it. If a search function returns a dictionary but the UI doesn't print it, the data simply vanishes into the void.