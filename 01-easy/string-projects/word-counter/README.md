# Terminal Word Counter

A pure Python text analysis engine that parses strings into granular metrics, heavily emphasizing data deduplication and whitespace sanitization.

## Project Structure
* `logic.py`: The "Analysis Engine". Strips, splits, and converts strings into mathematical lengths, returning a cleanly packaged dictionary of document metrics.
* `main.py`: The "UI". Runs a continuous testing loop, actively preventing empty inputs and formatting the returned dictionary into a highly readable, single-line dashboard.

## Features
* **Whitespace Sanitization:** Utilizes Python's default `.split()` method (with no arguments) to automatically destroy all spaces, tabs, and newlines before counting words, preventing double-spaces from registering as false words.
* **Data Deduplication:** Implements Python's native `set()` data structure to instantly cast the word list into a mathematical set, aggressively filtering out duplicate strings to calculate unique word counts.
* **Bulletproof Input Intercepts:** Uses `if not text.strip():` to catch empty string inputs, accounting for both standard empty returns and accidental whitespace entries before the logic engine fires.

---

## Lessons Learned

**1. The Power of `set()`**
* **The Concept:** Finding unique values in a list normally requires building an empty array, looping through the target data, and asking `if item not in new_list: append(item)`.
* **The Lesson:** Python's `set()` object automatically rejects duplicate entries. Wrapping a list in `set()` instantly deduplicates the data in C-optimized speed, drastically simplifying data analysis pipelines.

**2. The Space Trap (`.split(" ")` vs `.split()`)**
* **The Concept:** Preserving spaces requires explicit instructions, while counting words requires the destruction of spaces.
* **The Lesson:** Using `.split(" ")` (like in a Text Reverser) splits exactly at single space marks, which can leave empty string fragments if a user double-spaces. Using `.split()` automatically handles all whitespace sanitization natively, guaranteeing a clean list of actual words.