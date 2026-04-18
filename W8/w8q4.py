##start = 1
##end = 6
start = int(input("Enter start value: "))
end = int(input("Enter end value: "))
result = []
for x in range(start, end):
    val=5 * x**3
    result.append((x,val))

print("Generated List:", result)
