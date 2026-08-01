students = {}

while True:
    print("\n1.Add 2.Search 3.Display 4.Exit")
    choice = int(input("Enter choice: "))

    if choice == 1:
        sid = input("Student ID: ")
        name = input("Name: ")

        m1 = int(input("Mark 1: "))
        m2 = int(input("Mark 2: "))
        m3 = int(input("Mark 3: "))

        if 0 <= m1 <= 100 and 0 <= m2 <= 100 and 0 <= m3 <= 100:
            students[sid] = {"name": name, "marks": [m1, m2, m3]}
        else:
            print("Invalid marks")

    elif choice == 2:
        sid = input("Student ID: ")
        if sid in students:
            print(students[sid])
        else:
            print("Student not found")

    elif choice == 3:
        highest = 0

        for sid in students:
            marks = students[sid]["marks"]
            average = (marks[0] + marks[1] + marks[2]) / 3

            if average >= 80:
                grade = "A"
            elif average >= 70:
                grade = "B"
            elif average >= 60:
                grade = "C"
            elif average >= 50:
                grade = "D"
            else:
                grade = "F"

            print(students[sid]["name"], average, grade)

            if average > highest:
                highest = average

        print("Highest Average:", highest)

    elif choice == 4:
        break