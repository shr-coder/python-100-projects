# Project: Age Calculator & 18+ Checker


current_year = 2027


birth_year = int(input("Enter Your Birth Year: "))
 

age =  current_year - birth_year

# Check if the birth year is valid and whether the user is 18 or older

if age <0:
    print("Invalid birth year!, You cann't bron in the future")

elif age>=18 :
    print(f"You are {age}years old.You are  Adult")

else:
    print(f"You are {age}years old. Yor are  Minor")    
