# Project 02: Simple Calculator
# Taking two numbers as input from the user and converting them to float (decimal)
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

# Performing basic arithmetic operations
addition = num1 + num2
subtraction = num1 - num2
multiplication = num1 * num2

# Printing the results using f-strings
print(f"Addition: {addition}")
print(f"Subtraction: {subtraction}")
print(f"Multiplication: {multiplication}")

# Checking if the second number is not zero before dividing to avoid an error
if num2 != 0:
    division = num1 / num2
    print(f"Division: {division}")
else:
    print("Division: Cannot divide by zero!")
