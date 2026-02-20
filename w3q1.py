n = int(input("Enter number of prices:"))
sum=0
product=1
for i in range(n):
    price = int(input("Enter price: "))
    sum = sum+price
    product = product*price
average = sum/n
print("SUM = ", sum)
print("PRODUCT = ", product)
print("AVERAGE = ", average)

    
 
