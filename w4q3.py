import math

def effective_area(R, r):
    if R <= r:
        return "Invalid input: R must be greater than r"
    usable_area= math.pi * (R**2 - r**2)
    return usable_area

R = float(input("Enter outer radius R: "))
r = float(input("Enter inner radius r: "))

area = effective_area(R, r)
print("Effective usable area =", area)
