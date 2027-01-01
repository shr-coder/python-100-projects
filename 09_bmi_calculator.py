# Project 9  BMI Calculator (Using Feet and Inches)

weight =  float(input("Enter your weight in kg: "))
feet = int(input("Enter your height (feet):"))
inches = float(input("Enter remaining height (inches):"))

# Convert height from feet & inches to meters (1 inch = 0.0254 meters)

total_inches = (feet*12) + inches
height_meters =  total_inches * 0.0254

# Calculate BMI 

bmi = weight/(height_meters**2)

print(f"Your BMI is : {bmi:.2f}")

# Determine and print the BMI category

if bmi<18.5 :
    print ("Category : Underceight")
elif bmi<25:
    print("Category : Normal weight ")
elif bmi <30 :
    print ("Category : Overwight")        

else:
    print ("Category : obese")
