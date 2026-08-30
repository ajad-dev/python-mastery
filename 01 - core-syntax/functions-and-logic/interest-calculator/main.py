import logic

def validated_value_input(input_type : str, conversion : type[int | float] ) -> int | float:

    """ This is for validating any int or float value inputs. """

    while True:

        try:
            value : int | float = conversion(input(f"Enter {input_type} : "))
        except ValueError:
            print(f"{input_type} should be a number.")
            continue

        if value <= 0:
            print(f"{input_type} should be a positive number.")
            continue

        return value

def result_printer(result_dict : dict[str,float]) -> None:

    for key, value in result_dict.items():
        print(f"{key} - {value:.2f}")



while True:

    print("""
    
        What do you want to calculate ?
        -------------------------------
        
            1) Simple Interest
            2) Compound Interest
        
                    or
                
            enter 'q' to QUIT app
        
        -------------------------------    
    
        """)


    choice = input("Enter Your Choice Here : ").strip().lower()

    if choice == "1":

        result = logic.simple_interest (

                    validated_value_input("principal", float),
                    validated_value_input("annual rate", float),
                    validated_value_input("years of investment", int)

                                        )

        result_printer(result)

    elif choice == "2":

        result = logic.compound_interest(

                    validated_value_input("principal", float),
                    validated_value_input("annual rate", float),
                    validated_value_input("years of investment", int),
                    validated_value_input("frequency per year", int)

                                        )

        result_printer(result)

    elif choice == "q":

        break

    else:
        print("Invalid Choice")