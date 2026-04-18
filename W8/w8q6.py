text = input("enter text:")
frequency = {}
for char in text:
    frequency[char] = frequency.get(char, 0) + 1

print("Character Frequency:")
for key, value in frequency.items():
    print(f"{key}: {value}")
