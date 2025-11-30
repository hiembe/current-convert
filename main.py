
import requests

API_KEY = "c66da9eadeef7d45788c9e8e"
BASE_URL = f"https://v6.exchangerate-api.com/v6/{API_KEY}/latest"

def convert(from_currency, to_currency, amount):
    url = f"{BASE_URL}/{from_currency}"
    data = requests.get(url).json()

    if data["result"] != "success":
        print("API error:", data.get("error", "unknown"))
        return

    rate = data["conversion_rates"].get(to_currency)
    if not rate:
        print(f"Rate for {to_currency} not found.")
        return

    result = amount * rate
    print(f"{amount} {from_currency} = {result:.2f} {to_currency}")

def run():
    print("Currency Converter")
    from_currency = input("Enter the currency you want to convert from (e.g., USD): ").upper()
    to_currency = input("Enter the currency you want to convert to (e.g., NGN): ").upper()
    try:
        amount = float(input("Enter the amount: "))
    except ValueError:
        print("Invalid amount format; please enter a number.")
        return

    convert(from_currency, to_currency, amount)

run()