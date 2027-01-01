# Project 08: Leap Year Checker 

year = int(input("Enter a year :  "))


# Check if the year is a leap year
# Rule: Divisible by 4 and not by 100, OR divisible by 400

if (year%4==0 and year %100 !=0)or (year%400==0):
    print(f"{year}is a Leap year.")

else:
    print(f"{year }is not a Leap year ")
