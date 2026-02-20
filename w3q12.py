a = int(input("enter number a: "))
b = int(input("enter number b: "))
while b != 0:
    a, b = b, a % b
print("GCD:",a)
