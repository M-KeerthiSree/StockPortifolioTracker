stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 190
}

portfolio = {}
total_investment = 0

print("===== Stock Portfolio Tracker =====")

n = int(input("Enter the number of different stocks: "))

for i in range(n):
    stock = input(f"\nEnter Stock {i + 1} Name: ").upper()

    if stock in stock_prices:
        quantity = int(input("Enter Quantity: "))
        portfolio[stock] = quantity
    else:
        print("Stock not available in our database!")

print("\n------ Portfolio Summary ------")

for stock, quantity in portfolio.items():
    value = stock_prices[stock] * quantity
    total_investment += value
    print(f"{stock} : {quantity} shares * ${stock_prices[stock]} = ${value}")

print("-------------------------------")
print(f"Total Investment Value = ${total_investment}")

# Save result to a text file
with open("portfolio_summary.txt", "w") as file:
    file.write("Stock Portfolio Summary\n")
    file.write("-------------------------\n")

    for stock, quantity in portfolio.items():
        value = stock_prices[stock] * quantity
        file.write(f"{stock}: {quantity} shares = ${value}\n")

    file.write(f"\nTotal Investment Value = ${total_investment}")

print("\nPortfolio summary has been saved to 'portfolio_summary.txt'")