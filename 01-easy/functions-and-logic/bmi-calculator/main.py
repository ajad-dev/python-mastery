import logic

while True:

    raw_height : str = input("Enter Height in Meters : ")
    raw_weight : str = input("Enter Weight in Kilograms : ")

    try:
        height : float = float(raw_height)
        weight: float = float(raw_weight)

    except ValueError:
        print("Values Should be Numbers.")
        continue

    if height <= 0:
        print("Height Can't Be 0 or Lower than 0.")
        continue
    if weight <= 0:
        print("Weight Can't Be 0 or Lower than 0.")
        continue

    score : float = logic.bmi_formula(height, weight)
    category : str = logic.bmi_classifier(score)

    print(f"""
    
            Height - {height}m 
            Weight - {weight}kg
            BMI Score - {score:.2f}
            Category - {category}

        """)