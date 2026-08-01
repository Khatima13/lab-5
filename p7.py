student = {
    "name": "Ali",
    "id": "101",
    "program": "Computer Science",
    "year": 1
}

print("Original Dictionary:")
print(student)

student["year"] = int(input("Enter new year of study: "))

student["email"] = input("Enter email: ")

print("\nUpdated Dictionary:")
for key, value in student.items():
    print(key, ":", value)

if "phone" in student:
    print("Phone key exists.")
else:
    print("Phone key does not exist.")