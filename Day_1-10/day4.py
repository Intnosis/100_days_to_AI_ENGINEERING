
# ==========================================
# IntSyst - Day 4 of 100
# Python Functions
# Python Fundamentals to AI Engineering
# ==========================================

print("====================================")
print("             IntSyst")
print("       Python to AI Engineering")
print("          DAY 4: FUNCTIONS")
print("====================================")

# ------------------------------------------
# PART 1: CREATING A FUNCTION
# ------------------------------------------

print("\n--- PART 1: CREATING A FUNCTION ---")

# Define a function using the def keyword.

def greet():
    print("Hello, Future AI Engineer!")
    print("Welcome to IntSyst!")

# Call the function to execute its instructions.
greet()

# ------------------------------------------
# PART 2: FUNCTION PARAMETERS
# ------------------------------------------

print("\n--- PART 2: FUNCTION PARAMETERS ---")

# Parameters allow functions to receive information.

def greet_user(name):
    print(f"Hello, {name}!")
    print("Welcome to Python Programming.")

# Pass different arguments when calling the function.
greet_user("Cristina")
greet_user("Alex")
greet_user("Jordan")

# ------------------------------------------
# PART 3: MULTIPLE PARAMETERS
# ------------------------------------------

print("\n--- PART 3: MULTIPLE PARAMETERS ---")

def student_information(name, age, course):
    print(f"Name: {name}")
    print(f"Age: {age}")
    print(f"Course: {course}")

student_information("Cristina", 23, "BSIT")

# ------------------------------------------
# PART 4: RETURN STATEMENT
# ------------------------------------------

print("\n--- PART 4: RETURN STATEMENT ---")

# Return sends a result back to the caller.

def add_numbers(a, b):
    result = a + b
    return result

answer = add_numbers(10, 5)

print(f"Addition Result: {answer}")

# ------------------------------------------
# PART 5: MULTIPLE CALCULATION FUNCTIONS
# ------------------------------------------

print("\n--- PART 5: CALCULATION FUNCTIONS ---")

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error: Cannot divide by zero."
    return a / b

print("Addition:", add(10, 5))
print("Subtraction:", subtract(10, 5))
print("Multiplication:", multiply(10, 5))
print("Division:", divide(10, 5))
print("Division by zero:", divide(10, 0))

# ------------------------------------------
# PART 6: DEFAULT PARAMETERS
# ------------------------------------------

print("\n--- PART 6: DEFAULT PARAMETERS ---")

# A default value is used when no argument is provided.

def introduce(name, country="Philippines"):
    print(f"My name is {name}.")
    print(f"I am from {country}.")

introduce("Cristina")
introduce("Alex", "Japan")

# ------------------------------------------
# PART 7: LOCAL AND GLOBAL VARIABLES
# ------------------------------------------

print("\n--- PART 7: LOCAL AND GLOBAL VARIABLES ---")

# A global variable can be accessed throughout this module.
message = "Welcome to IntSyst!"

def display_message():
    # This is a local variable.
    greeting = "Learning Python Functions"
    
    print(message)
    print(greeting)

display_message()

# ------------------------------------------
# PART 8: FUNCTION WITH USER INPUT
# ------------------------------------------

print("\n--- PART 8: FUNCTION WITH USER INPUT ---")

def calculate_square(number):
    return number * number

try:
    user_number = float(input("Enter a number: "))

    result = calculate_square(user_number)

    print(f"The square of {user_number} is {result}")

except ValueError:
    print("Invalid input! Please enter a valid number.")

# ------------------------------------------
# PART 9: PRACTICAL PROJECT
# SIMPLE CALCULATOR USING FUNCTIONS
# ------------------------------------------

print("\n--- PART 9: SIMPLE CALCULATOR ---")

def calculator(num1, operator, num2):

    if operator == "+":
        return num1 + num2

    elif operator == "-":
        return num1 - num2

    elif operator == "*":
        return num1 * num2

    elif operator == "/":

        if num2 == 0:
            return "Error: Cannot divide by zero."

        return num1 / num2

    else:
        return "Invalid operator."

try:
    first_number = float(input("Enter first number: "))
    operator = input("Enter operator (+, -, *, /): ")
    second_number = float(input("Enter second number: "))

    calculation_result = calculator(
        first_number,
        operator,
        second_number
    )

    print("Result:", calculation_result)

except ValueError:
    print("Invalid input! Please enter numbers.")

# ------------------------------------------
# DAY 4 SUMMARY
# ------------------------------------------

print("\n====================================")
print("          DAY 4 COMPLETED!")
print("====================================")

print("Today, you learned:")
print("1. Defining Functions")
print("2. Calling Functions")
print("3. Parameters and Arguments")
print("4. Multiple Parameters")
print("5. Return Statements")
print("6. Calculation Functions")
print("7. Default Parameters")
print("8. Local and Global Variables")
print("9. Functions with User Input")
print("10. Building a Simple Calculator")

print("\nNext Lesson: Day 5 - Python Data Structures")
print("Keep Learning with IntSyst!")
print("====================================")