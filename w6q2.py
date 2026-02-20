t1 = float(input("Enter first temperature: "))
t2 = float(input("Enter second temperature: "))
t3 = float(input("Enter third temperature: "))

if t1 < t2:
        if t1 < t3:
            lowest = t1
        else:
            lowest = t3
else:
    if t2 < t3:
        lowest = t2
    else:
        lowest = t3

print("Lowest temperature is:", lowest)
    
