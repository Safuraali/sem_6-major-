product_name = input("Enter product name: ")

if len(product_name) < 2:
    sku = ""
else:
    sku = product_name[:2] + product_name[-2:]

print("SKU Code:", sku)
