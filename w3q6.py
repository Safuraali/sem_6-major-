a = int(input("Enter first integer a: "))
b = int(input("Enter second integer b: "))
a = a ^ b
b = a ^ b
a = a ^ b
print("After swapping:")
print("a =", a)
print("b =", b)
