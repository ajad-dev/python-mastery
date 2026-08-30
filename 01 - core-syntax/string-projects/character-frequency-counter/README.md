# Terminal Character Frequency Counter

A pure Python text analysis tool that calculates the occurrence of individual alphabetical characters in a string, heavily emphasizing algorithmic time complexity and optimized dictionary operations.

## Project Structure
* `logic.py`: The "Counting Engine". Sanitizes the input string to remove spaces and punctuation, then utilizes a single-pass `for` loop to accurately tally characters without triggering dictionary `KeyError` crashes.
* `main.py`: The "UI". Runs a continuous analysis loop, safely intercepts escape commands, and iterates through the returned dictionary to present the data cleanly.

## Features
* **Linear Time Complexity $O(n)$:** Avoids the performance-crushing trap of nested loops by ensuring the application only iterates through the string exactly once, making it capable of analyzing massive blocks of text instantly.
* **The `.get()` Optimization:** Replaces bulky `if/else` existence checks with Python's native `.get(key, default)` dictionary method, compressing the counting logic into a single, highly idiomatic line of code.
* **Aggressive Sanitization:** Utilizes the `.isalpha()` string method inside a list comprehension to strip numbers, spaces, and punctuation, ensuring only valid letters are counted and avoiding "dirty" dictionary keys.

---

## Lessons Learned

**1. Time Complexity and Nested Loops (The $O(n^2)$ Trap)**
* **The Mistake:** Using a `for` loop *inside* another `for` loop to count characters forces the computer to scan the entire string over and over again for every single letter. A 100-character sentence would result in 10,000 operations.
* **The Fix:** A single `for` loop paired with a dictionary allows the algorithm to just scan the sentence from left to right exactly once, turning those 10,000 operations into just 100.

**2. Bypassing the `KeyError`**
* **The Concept:** Attempting to add a value to a dictionary key that does not exist yet (`dict["a"] += 1`) will fatally crash the program.
* **The Fix:** The `.get(key, 0)` method acts as a safety net. It attempts to grab the key's current value, but if the key doesn't exist, it safely returns `0` instead of crashing. By writing `dict[char] = dict.get(char, 0) + 1`, the dictionary handles both creating new keys and updating existing ones simultaneously.