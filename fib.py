n = int(input("enter number: "))
a, b = 0, 1
while b < n:
            a, b = b, a + b
if b == n or n==0:
                print("Fibonacci number")
else:
                print("Not a Fibonacci number")
