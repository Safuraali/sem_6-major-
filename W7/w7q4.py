def find_signal_sync(a, b):
    if b == 0:
        return a
    else:
        return find_signal_sync(b, a % b)

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
print("GCD:", find_signal_sync(a, b))
