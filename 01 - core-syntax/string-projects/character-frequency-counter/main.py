import logic

while True:

    user_input : str = input("Enter a sentence to analyze (or 'q' to quit) : ")

    if user_input == "q":
        break

    result = logic.character_frequency_counter(user_input)

    for key, value in result.items():
        print(f"{key} - {value}")