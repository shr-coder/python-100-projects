#Project 11: Currency Converter (BDT <-> USD <-> EUR)

# Fixed exchange rates (approximate reference rates)

USD_TO_BDT = 120.0
EUR_TO_BDT = 130.0
EUR_TO_USD = 1.088


amount =  float(input("Enter the amount : "))
currency = input("Enter currency (BDT, USD, or EUR):").strip().upper()


# Convert based on the selected currency

if currency == "BDT":
    usd = amount/USD_TO_BDT
    eur = amount/EUR_TO_BDT

    print(f"{amount:.2f}BDT={usd:.2f}USD")
    print(f"{amount:.2f}BDt ={eur:.2f}EUR")

elif currency == "EUR":
    bdt = amount * EUR_TO_BDT
    usd = amount * EUR_TO_USD

    print(f"{amount:.2f}EUR = {bdt:.2f}BDT")
    print(f"{amount:.2f}ERU = {usd:.2f}USD")

elif currency =="USD":
    bdt = amount * USD_TO_BDT
    eur = amount / EUR_TO_USD

    print(f"{amount:.2f} USD = {bdt:.2f}BDT")
    print(f"{amount:.2f}USD = {eur:.2f}EUR")
else:
    print("Invalid currency! Please enter , BDT, USD, or EUR")

