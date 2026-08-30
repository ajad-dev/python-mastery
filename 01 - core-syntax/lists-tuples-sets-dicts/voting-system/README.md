# Terminal Voting System

A state-mutation engine utilizing a flat dictionary architecture to track dynamic entities and increment integer counters safely.

## Project Structure
* `logic.py`: The "Polling Engine". Initializes an in-memory dictionary database, safeguards against accidental key resets, and utilizes list comprehensions to mathematically isolate top values (including ties).
* `main.py`: The "UI". Employs robust validation loops and parses boolean return flags from the engine to notify the user of successful or failed state mutations.

## Features
* **Safe State Initialization:** Checks `if name not in db:` before initializing a candidate to `0`, ensuring existing vote counts are never accidentally wiped out by a duplicate registration.
* **Boolean Feedback Loops:** The `cast_vote` function returns `True` on success and `False` if the candidate does not exist, keeping print statements strictly in the UI layer while allowing the engine to mathematically reject invalid state mutations.
* **Tie-Breaker Logic:** Bypasses the alphabetical sorting flaw of `max(dict.keys())` by first extracting the highest numerical value (`max(db.values())`), and then using a list comprehension to extract all keys that match that integer perfectly.

---

## Lessons Learned

**1. Mutating Dictionary State**
* **The Concept:** Dictionary values are mutable and can be updated in place using standard operators.
* **The Lesson:** Using `db[name] += 1` allows for continuous state mutation. However, attempting to increment a key that does not exist triggers a `KeyError`, requiring pre-validation logic before the mutation occurs.

**2. List Comprehensions for Data Extraction**
* **The Concept:** Extracting specific keys based on their values requires iterating through the entire dictionary.
* **The Lesson:** `[k for k, v in db.items() if v == max_val]` is the industry standard for filtering a dictionary based on conditional values, returning an iterable list that perfectly handles both single-winner and multi-winner (tie) scenarios.
