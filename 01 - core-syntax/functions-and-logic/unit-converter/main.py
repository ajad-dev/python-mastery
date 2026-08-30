import logic

available_units = ", ".join(key for key in logic.vault)

while True:

    print(f"Available units: {available_units}")

    user_input = input("Enter your value ('q' to quite): ")

    if user_input == "q":
        break

    try:
        value = float(user_input)
    except ValueError:
        print("Value should be a number")
        continue

    if value <= 0:
        print("Value should be a positive number.")
        continue
    
    from_unit = input("Enter from unit : ").strip().lower()

    if from_unit not in logic.vault:
        print("From unit is currently unavailable.")
        continue

    to_unit = input("Enter to unit : ").strip().lower()

    if to_unit not in logic.vault:
        print("To unit is currently unavailable.")
        continue


    final_value = logic.convert(value, from_unit, to_unit)
    print(f"{final_value}{to_unit}")
    break