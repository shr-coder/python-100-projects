# Project 09: Grade Calculator

marks = float(input("Enter your marks(1-100) : "))

# Check if marks are valid and determine the grade

if marks < 0 or marks>100:
    print("Invalid marks!Please enter number between 0 nad 100")

elif marks >=80:
    print("Grade : A+")

elif marks >=70:
    print("Grade : A")
elif marks >=60:
    print("Grade:A-")
elif marks >=40:
    print('Grade:B')

else:
    print("Grade : F (Fail)")
