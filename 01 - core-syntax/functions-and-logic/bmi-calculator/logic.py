def bmi_formula(height : float, weight : float) -> float:
    return weight / height ** 2

def bmi_classifier(score : float) -> str:

    if score >= 30:
        return "Obese"

    elif 25 <= score < 30:
        return "Overweight"

    elif  18.5 <= score < 25:
        return "Normal weight"

    else:
        return "Underweight"