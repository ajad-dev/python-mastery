import logic

marks: list[int] = []

while True:

    raw_mark = input("Enter the mark (or 'd' to finish) : ")

    if raw_mark == "d":
        break

    try:
        mark = int(raw_mark)
    except ValueError:
        print("mark should be a integer.")
        continue

    if 100 >= mark >= 0:
        marks.append(mark)
        print("mark added successfully")

    else:
        print("mark should be in between 100 and 0.")


if marks:

    total = logic.total_calculator(marks)
    average = logic.average_calculator(marks)
    classifier = logic.average_classifier(average)

    print(f"""
    
            Total - {total}
            Average - {average}
            Grade - {classifier}

          """)

else:
    print("No marks entered.")