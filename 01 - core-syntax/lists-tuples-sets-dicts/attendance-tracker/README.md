# Terminal Attendance Tracker

A state management engine utilizing nested dictionaries and Python Sets to handle relational student data, deduplication, and mathematical dataset comparisons.

## Project Structure
* `logic.py`: The "State Manager". Initializes an in-memory database using a dictionary with distinct keys for a master roster (Set) and daily records (Nested Dictionary mapping Strings to Sets).
* `main.py`: The "UI". Employs isolated `while True` validation loops for nested user inputs (names and dates) before routing the sanitized data to the state manager.

## Features
* **Automatic Deduplication:** Relies on Python Sets rather than Lists for the master roster and daily records, mathematically preventing a student from being registered or marked present multiple times.
* **Set Difference Operations:** Uses the `-` operator (`roster - daily_attendance`) to instantly filter datasets and find absent students, bypassing the need for computationally expensive nested `for` loops.
* **Graceful Key Fallbacks:** Implements the dictionary `.get()` method to safely return an empty Set if a user searches for a date that does not exist in the records, preventing fatal `KeyError` crashes.

---

## Lessons Learned

**1. Sets vs. Lists**
* **The Concept:** Different data structures serve different architectural needs.
* **The Lesson:** Lists are ordered and allow duplicates. Sets are unordered, instantly deduplicate data, and support Venn-diagram mathematics (Union, Intersection, Difference). For binary states like attendance, Sets are the superior architectural choice.

**2. Dictionary Value Extraction**
* **The Concept:** Iterating over dictionaries defaults to yielding keys.
* **The Lesson:** When searching for data *inside* the dictionary's values (like counting a specific student's attendance across multiple dates), using `.values()` is required to extract the nested data structures for iteration, completely bypassing the keys.
