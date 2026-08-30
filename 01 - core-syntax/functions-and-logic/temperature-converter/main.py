import logic

def input_value(value_name : str) -> float:

    while True:

        try:
            value : float = float(input(f"enter {value_name} value here : "))
        except ValueError:
            print(f"{value_name} should be a float.")
            continue

        return value


while True:

    print("""
    
    choose your option
    ------------------    
        1. C to F 
        2. F to C         
        3. C to K         
        4. K to C 
        q. Quit
    ------------------
    
        """)

    choice : str = input("Enter your choice : ")

    if choice == "1":

        c = input_value("celsius")

        try:
            result = logic.celsius_to_fahrenheit(c)
        except ValueError as e:
            print(e)
            continue

        print(f"Result: {result['fahrenheit']:.2f} F")

    elif choice == "2":

        f = input_value("fahrenheit")

        try:
            result = logic.fahrenheit_to_celsius(f)
        except ValueError as e:
            print(e)
            continue

        print(f"Result: {result['celsius']:.2f} C")

    elif choice == "3":

        k = input_value("celsius")

        try:
            result = logic.celsius_to_kelvin(k)
        except ValueError as e:
            print(e)
            continue

        print(f"Result: {result['kelvin']:.2f} K")

    elif choice == "4":

        k = input_value("kelvin")

        try:
            result = logic.kelvin_to_celsius(k)
        except ValueError as e:
            print(e)
            continue

        print(f"Result: {result['celsius']:.2f} C")

    elif choice == "q":
        break

    else:
        print("invalid choice.")