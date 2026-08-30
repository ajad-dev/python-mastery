import logic

while True:

    choice : str = input("Enter Your Number (or 'q' to quit) : ")

    if choice == "q":
        break

    try:
        number : int = int(choice)
    except ValueError:
        print("Number should be a integer")
        continue

    if number == "q":
        break

    result : bool = logic.is_prime(number)

    if result:
        print("Yes... It is a prime number.")
    else:
        print("No... It is not a prime number.")