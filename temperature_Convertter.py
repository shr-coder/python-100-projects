# project 4 Temperature Converter (Celsius <-> Fahrenheit <-> Kelvin)

#takin temperature and unit value as a input from the use 

temp=float(input("Enter temperature valueL:"))
unit=input("Enter unitt(C for Celsius, F for Fahrenheit , K for Kelvin )").strip().upper()


# Converting based on the input unit

if unit =="C":
    f= (temp*9/5)+32
    k=temp + 273.16
    print(f"{temp}C={f:.2f}F")
    print(f"{temp}C={k:.2f}K")

elif unit == "F":
    c= (temp-32)*5/9
    k=c+273.16
    print(f"{temp}F = {c:.2f}")
    print(f"{temp}F={k:.2f}")

elif unit =="K":
    c=temp-23.16 
    f=(c*9/5)+32 
    print(f"{temp}K={c:.2f}C")
    print(f"{temp}K={f:.2F}") 


else :
    print("Invalide unit ! Please enter C, F, or K ")    


