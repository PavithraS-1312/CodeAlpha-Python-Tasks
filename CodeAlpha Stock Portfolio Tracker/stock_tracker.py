stocks = {
    'apple': 1800,
    'tesla': 2500,
    'google': 1400,
    'microsoft': 3200,
    'amazon': 1350,
    'tcs': 3500,
    'infosys': 1500,
    'reliance': 2800
}
print("Available stocks:",", ".join(stocks.keys()))
total_investment = 0

portfolio={}

while True:
    stock_name=input("Enter stock name (or done to finish):").lower()
    if stock_name=='done':
        break

    if stock_name not in stocks:
        print("Stock not available.")
        continue

    quantity=input("Enter quantity:")
    if not quantity.isdigit():
        print("Please enter a valid number.")
        continue
    quantity=int(quantity)

    investment=stocks[stock_name]*quantity
    total_investment+=investment
    portfolio[stock_name]=investment
    print(f"Investment for {stock_name}: {investment}")


print("Total portfolio value:",total_investment)

with open("portfolio.txt","w") as file:
    file.write("Stock portfolio summary\n")
    file.write("-----------------------\n")

    for stock, investment in portfolio.items():
        file.write(f"{stock}: {investment}\n")
    
    file.write("-----------------------\n")
    file.write(f"Total Investment: {total_investment}\n")