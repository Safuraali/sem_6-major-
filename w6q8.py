data = ['a', 10, '#', 25, 5.5, 'hello', 3]
total = 0
for item in data:
    if isinstance(item, (int, float)):
        total += item
print("Sum of numeric items:", total)
