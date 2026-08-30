import  logic

while True:

    user_input = input("Enter a year to check (or 'q' to quit) : ")

    if user_input == "q":
        break

    try:
        year = int(user_input)
    except ValueError:
        print("year should be a integer")
        continue

    if year <= 0:
        print("year should a positive number")
        continue

    status = logic.is_leap_year(year)

    if status:
        print(f"{year} is a leap year!")
    else:
        print(f"{year} is NOT a leap year.")