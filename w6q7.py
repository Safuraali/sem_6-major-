r1 = int(input("Enter starting ID (r1): "))
r2 = int(input("Enter ending ID (r2): "))
if r1 < r2:
    numbers = list(range(r1, r2 + 1))
    print("Generated list:", numbers)
else:
    print("r1 must be less than r2")
