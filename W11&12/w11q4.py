catalog = {}
sale = {}

n = int(input("Enter number of catalog items: "))

for i in range(n):
    item = input("Enter item name: ")
    price = int(input("Enter price: "))
    catalog[item] = price

m = int(input("Enter number of sale items: "))

for i in range(m):
    item = input("Enter sale item name: ")
    price = int(input("Enter sale price: "))
    sale[item] = price

catalog.update(sale)

print("Updated Catalog:", catalog)
