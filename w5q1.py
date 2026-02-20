import math
def largest(a, b, c):
    largest= max(a, b, c)
    print("The largest number is",largest)

def volume():
    ch = int(input("1.Cylinder \n2.Cube \n3.Cuboid : "))
    if ch == 1:
        r = float(input("Radius: "))
        h = float(input("Height: "))
        print("Volume =", 3.14 * r * r * h)
    elif ch == 2:
        a = float(input("Side: "))
        print("Volume =", a * a * a)
    elif ch == 3:
        l = float(input("Length: "))
        b = float(input("Breadth: "))
        h = float(input("Height: "))
        print("Volume =", l * b * h)

def area_rectangle(l, b):
    area=l * b
    print("Area =",area)

def circumference(r):
    circumference=2 * 3.14 * r
    print("Circumference =",circumference )
def swap(a, b):
    a, b = b, a
    print("After swap:", a, b)

def distance():
    x1 = int(input("x1: "))
    y1 = int(input("y1: "))
    x2 = int(input("x2: "))
    y2 = int(input("y2: "))
    print("Distance =", math.dist((x1,y1),(x2,y2)))

print("1.Largest \n2.Volume \n3.Area \n4.Circumference \n5.Swap \n6.Distance")
choice = int(input("Enter choice: "))

match choice:
    case 1:
        a=int(input()); b=int(input()); c=int(input())
        print("Largest =", largest(a,b,c))
    case 2:
        volume()
    case 3:
        l=int(input("L: ")); b=int(input("B: "))
        area_rectangle(l,b)
    case 4:
        r=int(input("Radius: "))
        circumference(r)
    case 5:
        a=int(input()); b=int(input())
        swap(a,b)
    case 6:
        distance()
