marks = {
    "Ali": 70,
    "Sara": 85,
    "John": 60,
    "Mina": 90,
    "David": 55
}

total = 0
count = 0
highest = 0

for student in marks:
    print(student, ":", marks[student])

    total = total + marks[student]
    count = count + 1

    if marks[student] > highest:
        highest = marks[student]

print("Average:", total / count)

print("Highest Mark:", highest)

print("Student(s) with Highest Mark:")
for student in marks:
    if marks[student] == highest:
        print(student)

print("Students scoring at least 60:")
for student in marks:
    if marks[student] >= 60:
        print(student)