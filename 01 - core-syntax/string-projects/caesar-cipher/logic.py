def encrypt(text: str, shift: int) -> str:

    encrypted_text: str = ""

    for char in text:

        if not char.isalpha():
            encrypted_text += char
        else:

            if char.islower():
                baseline = 97
            else:
                baseline = 65

            alpha_index: int = ord(char) - baseline
            shifted_index: int = (alpha_index + shift) % 26
            new_char: str = chr(shifted_index + baseline)

            encrypted_text += new_char

    return encrypted_text


def decrypt(text: str, shift: int) -> str:

    return encrypt(text, -shift)
