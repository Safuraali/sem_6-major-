a=int(input("enter marks in subject 1:"))
b=int(input("enter marks in subject 2:"))
c=int(input("enter marks in subject 3:"))
highest=a
if b > highest:
    highest = b
if c > highest:
    highest = c
print(f"Highest score is {highest}")
