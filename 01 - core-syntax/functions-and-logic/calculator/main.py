import operations

def validated_value_input(number : str , division : bool = False) -> int:

    while True:
        try:
            value = int(input(f"Enter Value {number} : "))
            if division and number == "02":
                    if value == 0:
                        raise ValueError("The Divider Can't Be 0)")
        except ValueError as e:
            print(e)
        else:
            return value


def result_printer(result : dict[str, str]) -> None:

    print()

    for key , value in result.items():
        print(f"{key:<10} - {value}")

while True:

    print("""
    
    Choose Your Operation and Enter it Below
    
    ---------------------------------------
    
            1) Addition (+)
            2) Subtraction (-)
            3) Multiplication (*)
            4) Division (/)
            5) Floor division (//)
            6) Modulus (%)
            7) Exponentiation (**)
    
    ----------------------------------------
    
    """)

    choice = input("Enter the number of the choice : ").strip()

    if choice == "1":

        result_printer(operations.add(
                validated_value_input("01"),
                validated_value_input("02")
        ))


    elif choice == "2":

        result_printer(operations.subtract(
                validated_value_input("01"),
                validated_value_input("02")
        ))

    elif choice == "3":

        result_printer(operations.multiplier(
                validated_value_input("01"),
                validated_value_input("02")
        ))

    elif choice == "4":

        result_printer(operations.division(
                validated_value_input("01"),
                validated_value_input("02", division=True)
        ))

    elif choice == "5":

        result_printer(operations.floor_division(
                validated_value_input("01"),
                validated_value_input("02", division=True)
        ))

    elif choice == "6":

        result_printer(operations.modulus(
                validated_value_input("01"),
                validated_value_input("02", division=True)
        ))

    elif choice == "7":

        result_printer(operations.exponentiation(
                validated_value_input("01"),
                validated_value_input("02")
        ))

    else:
        print("Invalid Choice")