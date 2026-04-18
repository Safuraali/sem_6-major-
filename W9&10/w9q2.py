n = int(input("Enter number of product IDs: "))
product_list = []
for i in range(n):
    x = int(input("Enter product ID: "))
    product_list.append(x)
item = int(input("Enter item to search: "))
if item in product_list:
    print(item," is Found in the List")
else:
    print(item," is Not Found in the List")
