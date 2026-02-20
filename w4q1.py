def average(marks):
    return sum(marks) / len(marks)

def celsius_to_fahrenheit(c):
    temp=(c * 9/5) + 32
    return temp

def rectangle_perimeter(l, b):
   if l<0 or b<0:
     print("error")
   else:
     perimeter=2 * (l + b)
     return perimeter

n=int(input("enter number of marks in list:"))
marks = []
for i in range(n):
    m = float(input("Enter mark: "))
    marks.append(m)

celsius = float(input("Enter temperature in Celsius: "))
length = float(input("Enter length of rectangle: "))
breadth = float(input("Enter breadth of rectangle: "))

print("Average =", average(marks))
print("Fahrenheit =", celsius_to_fahrenheit(celsius))
print("Perimeter =", rectangle_perimeter(length, breadth))
