def total_calculator(marks : list[int]) -> int:
    return  sum(marks)

def average_calculator(marks : list[int]) -> float:
    return sum(marks) / len(marks)

def average_classifier(average : float) -> str:

    if average >= 75:
        return "A"
    elif average >= 65:
        return "B"
    elif average >= 55:
        return "C"
    elif average >= 35:
        return "S"
    else:
        return "F"