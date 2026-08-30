import random

def secret_number_generator() -> int:
    number = random.randint(1,100)
    return number

def evaluator(user_guess : int, secret_number : int) -> str:

    if user_guess == secret_number:
        return "correct"

    elif user_guess > secret_number:
        return "high"

    else:
        return "low"