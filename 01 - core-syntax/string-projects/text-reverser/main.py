import logic

while True:

    print("""

            1. full reverse
            2. word reverse
            3. reverse each word        

        """)
    
    choice = input("enter your choice (or 'q' to quit) : ")

    if choice == "q":
        break

    string = input("enter the string here : ")

    if choice == "1":

        result = logic.full_reverse(string)
        print(f" before - {result["before"]} \n after - {result["after"]}")
    
    elif choice == "2":

        result = logic.word_reverse(string)
        print(f" before - {result["before"]} \n after - {result["after"]}")
    
    elif choice == "3":

        result = logic.reverse_each_word(string)
        print(f" before - {result["before"]} \n after - {result["after"]}")

    else:
        print("invalid choice")