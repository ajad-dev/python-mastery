import string

def password_validater(password : str):

    is_long = len(password) >= 8

    has_lowercase = any(char.islower()
                        for char in password)

    has_uppercase = any(char.isupper()
                        for char in password)

    has_digit = any(char.isdigit()
                    for char in password)

    has_punctuation = any(char in string.punctuation
                            for char in password)

    score = 0
    feedback = []

    if is_long:
        score += 1
    else:
        feedback.append("Password should be at least 8 characters long.")

    if has_lowercase:
        score += 1
    else:
        feedback.append("Password should contain at least one lowercase character.")

    if has_uppercase:
        score += 1
    else:
        feedback.append("Password should contain at least one uppercase character.")

    if has_digit:
        score += 1
    else:
        feedback.append("Password should contain at least one digit.")

    if has_punctuation:
        score += 1
    else:
        feedback.append("Password should contain at least one special character.")

    return {"score": score,
            "feedback": feedback}