# Project 10: Simple Interest Calculator

principal =  float(input("Enter the pricipal amount:"))
rate = float(input('Enter the anual interest rate(%):'))
time = float(input("Enter the time period(in years ):"))


# Calculate simple interest and total amount
simple_interest = (principal * rate*time)/100
total_amount = principal +simple_interest

print(f"Simple Interest:{simple_interest:.2f}")
print(f"Total Amount(Principal +Interest):{total_amount:.2f}")
