# ==========================================
# IntSyst - Day 2 of 100
# Python Conditional Statements
# Python to AI Engineering
# ==========================================

print("====================================")
print("             IntSyst")
print("       Python to AI Engineering")
print("====================================")

print("\nSTUDENT GRADE CALCULATOR")
print("------------------------------------")

# PART 1: GET USER INFORMATION

name = input("Enter student name: ")
score = float(input("Enter student score (0-100): "))

print("\n------------------------------------")
print("STUDENT INFORMATION")
print("------------------------------------")

print(f"Student Name: {name}")
print(f"Score: {score}")

# PART 2: VALIDATE SCORE

if score < 0 or score > 100:

    print("\nInvalid score!")
    print("Please enter a score between 0 and 100.")

else:

    # PART 3: DETERMINE GRADE

    if score >= 90:
        grade = "A"
        remark = "Excellent!"

    elif score >= 85:
        grade = "B"
        remark = "Very Good!"

    elif score >= 80:
        grade = "C"
        remark = "Good!"

    elif score >= 75:
        grade = "D"
        remark = "Passed!"

    else:
        grade = "F"
        remark = "Failed."

    # PART 4: DETERMINE PASSING STATUS

    if score >= 75:

        if score >= 90:
            status = "Passed with Excellence"

        else:
            status = "Passed"

    else:
        status = "Failed"

    # PART 5: DISPLAY RESULTS

    print("\n====================================")
    print("           GRADE RESULTS")
    print("====================================")

    print(f"Student: {name}")
    print(f"Score: {score}")
    print(f"Grade: {grade}")
    print(f"Remark: {remark}")
    print(f"Status: {status}")

    print("====================================")

print("\nThank you for using IntSyst!")
print("Keep learning and keep coding!")