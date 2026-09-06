import json
import yfinance as yf

try:
    with open("portfolio.json", "r") as f:  #loads portfolio from file if it exists
        portfolio = json.load(f)
except FileNotFoundError:                                          # if it doesnt exist, defaults to a hardcoded set that is
    portfolio = {"AAPL": 67.00, "NVDA": 420.00, "MSFT": 1002.00}   # later updated to realtime prices and creates .json file
    with open("portfolio.json", "w") as f:
        json.dump(portfolio, f)

def addStock():                                                     # function asks user for stock ticker they want to add, then writes it to
    stockTicker = input("Stock ticker? : ").upper()                 # portfolio.json and also prints the name and price
    stock = yf.Ticker(stockTicker)

    try:
        price = stock.info["currentPrice"]
    except KeyError:
        print(f"'{stockTicker}' doesn't look like a valid ticker — no price data returned. Try again.")
        return

    portfolio[stockTicker] = price
    print(f"{stockTicker} has been added to dictionary at a price of £{portfolio[stockTicker]}.")
    with open("portfolio.json", "w") as f:
        json.dump(portfolio, f)

for key, value in portfolio.items():                # loop over portfolio dictionary that updates stock prices everytime code is executed
    stock = yf.Ticker(key)
    try:
        portfolio[key] = stock.info["currentPrice"]
    except KeyError:
        print(f"Could not refresh price for '{key}' — keeping last known price of £{value}.")

loop = True
while loop == True:
    userStock = input("Which stock would you like to load?").upper() # asks user for stock ticker, converts to uppercase for dictionary consistency
    if userStock in portfolio:
        print(f"Stock {userStock} exists in portfolio.")
        print(f"Current price: £{portfolio[userStock]}")
        retry = input("Would you like to search again? (y/n)").lower() # keeps while loop enabled if they want to search for more stocks, breaks loop otherwise
        if retry == "y":
            loop = True
        else:
            print("Thank you for using PriceTracker.")
            break
    else:
        newStock = input("Stock not found. Would you like to add a new stock? (y/n)").lower() # if a stock is not found in the dictionary, the user can add a stock that will
        if newStock == "y":                                                                   # save to portfolio.json permanently
            addStock()
            retry = input("Would you like to search again? (y/n)").lower() # keeps while loop enabled if they want to search for more stocks, breaks loop otherwise
            if retry == "y":
                loop = True
            else:
                print("Thank you for using PriceTracker.")
                break
        else:
            retry = input("Would you like to search again? (y/n)").lower() # keeps while loop enabled if they want to search for more stocks, breaks loop otherwise
            if retry == "y":
                loop = True
            else:
                print("Thank you for using PriceTracker.")
                break
