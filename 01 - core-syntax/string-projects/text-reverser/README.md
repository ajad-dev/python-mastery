# Terminal Text Reverser

A multi-tool string manipulation engine that explores the differences between character-level slicing and word-level list manipulation.

## Project Structure
* `logic.py`: The "Manipulation Engine". Contains three discrete functions that handle absolute string reversal, word-order reversal, and isolated character reversal.
* `main.py`: The "UI". Employs a continuous `while True` loop with a routed sub-menu, strictly evaluating the user's operational choice before prompting for the target string.

## Features
* **Explicit Splitting:** Bypasses Python's default `.split()` behavior (which destroys trailing spaces) by explicitly calling `.split(" ")`, preserving the user's exact spacing in the final output.
* **List Comprehensions:** Utilizes Python's inline `for` loops (list comprehensions) to apply the `[::-1]` slice to individual words inside an array before joining them back into a single string.
* **Syntax Safety:** Employs alternating string quotations (`'` inside of `""`) to safely access dictionary keys within f-strings.

---

## Lessons Learned

**1. `.split()` vs `.partition()`**
* **The Concept:** Different string methods are built for different parsing needs.
* **The Lesson:** `.partition()` is highly optimized for splitting a string exactly once (e.g., separating a key and a value at the first `=`). For full sentence manipulation where every word must be isolated, `.split()` is the correct architectural choice.

**2. List Comprehension Power**
* **The Concept:** Transforming data inside a list normally requires instantiating an empty list and running a multi-line `for/append` loop.
* **The Lesson:** `[word[::-1] for word in words]` condenses the extraction, transformation, and appending of the data into a single, highly readable line of code.