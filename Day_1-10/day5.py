
# ==========================================
# IntSyst - Day 5 of 100
# Python Data Structures
# Lists, Tuples, Sets, Dictionaries
# ==========================================

print("====================================")
print("              IntSyst")
print("       Python to AI Engineering")
print("       DAY 5: DATA STRUCTURES")
print("====================================")

# ------------------------------------------
# PART 1: PYTHON LISTS
# ------------------------------------------

print("\n--- PART 1: PYTHON LISTS ---")

# A list stores multiple items in one variable.

students = ["Cristina", "Alex", "Jordan", "Sam"]

print("Student List:", students)

# Access list elements using indexes.
# Python indexes start at 0.

print("First Student:", students[0])
print("Second Student:", students[1])
print("Last Student:", students[-1])

# Add an item.
students.append("Maria")
print("After Append:", students)

# Insert an item at a specific position.
students.insert(1, "Daniel")
print("After Insert:", students)

# Update an item.
students[0] = "Christine"
print("After Update:", students)

# Remove an item by value.
students.remove("Alex")
print("After Remove:", students)

# Remove an item using its index.
removed_student = students.pop(0)
print("Removed Student:", removed_student)
print("Final Student List:", students)

# Loop through a list.
print("\nDisplaying All Students:")

for student in students:
    print(student)

# ------------------------------------------
# PART 2: PYTHON TUPLES
# ------------------------------------------

print("\n--- PART 2: PYTHON TUPLES ---")

# A tuple stores multiple items.
# Unlike lists, tuples cannot be modified.

coordinates = (10, 20, 30)

print("Coordinates:", coordinates)

# Access tuple elements.

print("First Coordinate:", coordinates[0])
print("Second Coordinate:", coordinates[1])

# Count the number of elements.
print("Total Coordinates:", len(coordinates))

# Count how many times a value appears.
numbers = (1, 2, 2, 3, 4, 2)

print("Number 2 appears:", numbers.count(2), "times")

# Find the index of a value.
print("Index of 3:", numbers.index(3))

# The following would cause an error:
# coordinates[0] = 100

print("Tuples are immutable.")

# ------------------------------------------
# PART 3: PYTHON SETS
# ------------------------------------------

print("\n--- PART 3: PYTHON SETS ---")

# A set stores unique values.
# Duplicate elements are automatically removed.

numbers_set = {1, 2, 3, 3, 4, 4, 5}

print("Set:", numbers_set)

# Add an element.
numbers_set.add(6)
print("After Add:", numbers_set)

# Remove an element safely.
numbers_set.discard(2)
print("After Discard:", numbers_set)

# Check if an element exists.
print("Is 3 in the set?", 3 in numbers_set)

# Set operations.

set_a = {1, 2, 3, 4}
set_b = {3, 4, 5, 6}

# Union: combine unique elements.
print("Union:", set_a.union(set_b))

# Intersection: find common elements.
print("Intersection:", set_a.intersection(set_b))

# Difference: elements in A but not B.
print("Difference:", set_a.difference(set_b))

# ------------------------------------------
# PART 4: PYTHON DICTIONARIES
# ------------------------------------------

print("\n--- PART 4: PYTHON DICTIONARIES ---")

# A dictionary stores information using key-value pairs.

student = {
    "name": "Cristina",
    "age": 23,
    "course": "BSIT",
    "year": 4
}

print("Student Information:", student)

# Access values using keys.

print("Name:", student["name"])
print("Age:", student["age"])
print("Course:", student["course"])

# Use get() to safely access a key.
print("Email:", student.get("email", "Not provided"))

# Add a new key-value pair.
student["email"] = "cristina@example.com"
print("After Adding Email:", student)

# Update an existing value.
student["age"] = 24
print("After Updating Age:", student)

# Remove a key-value pair.
student.pop("year")
print("After Removing Year:", student)

# Display all dictionary information.
print("\nDisplaying Student Information:")

for key, value in student.items():
    print(key, ":", value)

# ------------------------------------------
# PART 5: NESTED DATA STRUCTURES
# ------------------------------------------

print("\n--- PART 5: NESTED DATA STRUCTURES ---")

# A dictionary can contain a list and another dictionary.

classroom = {
    "class_name": "Python Fundamentals",
    "students": [
        {
            "name": "Cristina",
            "grade": 95
        },
        {
            "name": "Alex",
            "grade": 90
        },
        {
            "name": "Jordan",
            "grade": 88
        }
    ]
}

print("Class Name:", classroom["class_name"])

print("\nStudent Grades:")

for record in classroom["students"]:
    print(
        record["name"],
        "-",
        record["grade"]
    )

# ------------------------------------------
# PART 6: PRACTICAL PROJECT
# STUDENT RECORD MANAGEMENT SYSTEM
# ------------------------------------------

print("\n--- PART 6: STUDENT RECORD SYSTEM ---")

# Store student records in a list of dictionaries.

student_records = [
    {
        "name": "Cristina",
        "age": 23,
        "course": "BSIT",
        "grade": 95
    },
    {
        "name": "Alex",
        "age": 22,
        "course": "BSIT",
        "grade": 90
    },
    {
        "name": "Jordan",
        "age": 21,
        "course": "BSCS",
        "grade": 85
    }
]

# Display all student records.

print("\nSTUDENT RECORDS")
print("------------------------------------")

for record in student_records:

    print("Name:", record["name"])
    print("Age:", record["age"])
    print("Course:", record["course"])
    print("Grade:", record["grade"])

    # Determine whether the student passed.
    if record["grade"] >= 75:
        print("Status: PASSED")
    else:
        print("Status: FAILED")

    print("------------------------------------")

# ------------------------------------------
# PART 7: SEARCH FOR A STUDENT
# ------------------------------------------

print("\n--- PART 7: SEARCH STUDENT ---")

search_name = input("Enter student name to search: ")

found = False

for record in student_records:

    if record["name"].lower() == search_name.lower():

        print("\nStudent Found!")
        print("Name:", record["name"])
        print("Age:", record["age"])
        print("Course:", record["course"])
        print("Grade:", record["grade"])

        found = True
        break

if not found:
    print("Student not found.")

# ------------------------------------------
# DAY 5 SUMMARY
# ------------------------------------------

print("\n====================================")
print("          DAY 5 COMPLETED!")
print("====================================")

print("Today, you learned:")
print("1. Python Lists")
print("2. List Indexing and Modification")
print("3. Python Tuples")
print("4. Tuple Methods")
print("5. Python Sets")
print("6. Set Operations")
print("7. Python Dictionaries")
print("8. Dictionary Methods")
print("9. Nested Data Structures")
print("10. Student Record Management")

print("\nNext Lesson: Day 6 - Python Strings")
print("Keep Learning with IntSyst!")
print("====================================")   