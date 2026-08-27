import logic

while True:

    print("""

        1. Add to class
        2. Mark as present
        3. Get Attendence Count
        4. Get Absent Students
        q. Quite

""")


    choice: str = input("Enter Your Choice: ")

    if choice == "q":
        break

    try:
        int_choice = int(choice)
    except ValueError:
        print("Choice should be a integer")
        continue

    if int_choice == 1:

        while True:

            name: str = input("Enter student name: ")

            if name:
                break
            else:
                print("Student name should not be empty")
                continue

        logic.add_to_roster(name)
        print("Done.")

    elif int_choice == 2:

        while True:

            name: str = input("Enter student name: ")

            if name:
                break
            else:
                print("Student name should not be empty")
                continue

        while True:

            date: str = input("Enter Class Date: ")

            if date:
                break
            else:
                print("Date should not be empty")
                continue


        logic.mark_present(date, name)
        print("Done.")

    elif int_choice == 3:

        while True:

            name: str = input("Enter student name: ")

            if name:
                break
            else:
                print("Student name should not be empty")
                continue

        result: int = logic.get_attendance_count(name)

        print(f"{name} was present for {result} days.")

    elif int_choice == 4:

        while True:

            date: str = input("Enter Class Date: ")

            if date:
                break
            else:
                print("Date should not be empty")
                continue

        student_list = logic.get_absent_students(date)

        if not student_list:
            print("Every Student is Present")
        else:

            for student in student_list:
                print(student)

    else:

        print("Invalid Choice")
