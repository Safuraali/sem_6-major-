x = int(input("Enter a number: "))

original = x
reverse = 0

while x > 0:
    digit = x % 10
    reverse = reverse * 10 + digit
    x //= 10

if original == reverse:
    print("True")
else:
    print("False")
