n = int(input("Enter number of prices: "))
prices = []
for i in range(n):
    value = int(input("Enter price: "))
    prices.append(value)
maximum = max(prices)
minimum = min(prices)
print("Maximum (Peak) price:", maximum)
print("Minimum (Trough) price:", minimum)
