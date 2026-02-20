import math

a = float(input("Enter side a: "))
b = float(input("Enter side b: "))
c = float(input("Enter side c: "))

if a + b > c and a + c > b and b + c > a:

    s = (a + b + c) / 2
    area = math.sqrt(s * (s - a) * (s - b) * (s - c))
    print("Area of triangle:", area)
    if a == b and b == c:
        print("Triangle is Equilateral")
    elif a == b or b == c or a == c:
        print("Triangle is Isosceles")
    else:
        print("Triangle is Scalene")

else:
    print("Not a valid triangle")
