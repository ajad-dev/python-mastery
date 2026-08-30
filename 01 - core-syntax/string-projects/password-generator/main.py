import logic

while True:

    try:
        length : int = int(input("Enter the length : "))

    except ValueError:
        print("Length should be a integer") # we are avoiding very large passwords
        continue

    if length > 25:
        print("Length should be lower than 25")
        continue

    else:

        use_upper : bool = input("Do you want to add uppercase letters (y/n) : ").strip().lower() == "y"
        use_numbers : bool = input("Do you want to add numbers (y/n) : ").strip().lower() == "y"
        use_symbols : bool = input("Do you want to add symbols (y/n) : ").strip().lower() == "y"

        password = logic.generate_password(
                                    length,
                                    use_upper,
                                    use_numbers,
                                    use_symbols
                                )

        print(f"password - {password['password']} \nlength - {password['length']}")

        break