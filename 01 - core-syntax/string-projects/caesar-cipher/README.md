# Terminal Caesar Cipher

A cryptography engine that shifts text characters along the ASCII table using base-10 numerical conversion and Modulo wrap-around mathematics.

## Project Structure
* `logic.py`: The "Cryptography Engine". Converts characters to their raw ASCII integer values, normalizes them to a 0-25 alphabet index, shifts them, and converts them back to strings.
* `main.py`: The "UI". Routes encryption and decryption requests while ensuring strict type-casting for the mathematical shift keys.

## Features
* **ASCII Normalization:** Utilizes `ord()` and `chr()` alongside variable baselines (65 for Uppercase, 97 for Lowercase) to safely manipulate letters without corrupting standard ASCII control characters.
* **Modulo Wrap-Around:** Implements `% 26` to force the shifted alphabet index into a closed loop, ensuring that shifting 'Z' by 1 seamlessly wraps back to 'A' without throwing an out-of-bounds index error.
* **DRY Architecture:** Bypasses redundant looping logic by treating decryption purely as an inverse-encryption operation (`encrypt(text, -shift)`), relying on Python's native handling of negative modulo evaluations.

---

## Lessons Learned

**1. The `ord()` and `chr()` Functions**
* **The Concept:** Computers do not comprehend alphabetical characters; they map integers to font glyphs using the ASCII standard.
* **The Lesson:** `ord()` translates a string character into its base ASCII integer. `chr()` translates the integer back. Mathematical cryptography requires converting text to these base integers before applying shift algorithms.

**2. The DRY Principle (Don't Repeat Yourself)**
* **The Concept:** Identical blocks of logic should not exist in multiple places within a codebase.
* **The Lesson:** Building a dedicated 15-line `decrypt()` function that mirrors the `encrypt()` function creates a maintenance liability. Because decryption is mathematically just encryption with a negative shift, the entire decryption function can be reduced to a single line that calls the encryption engine with an inverted key.
