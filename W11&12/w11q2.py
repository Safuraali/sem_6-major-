text = input("Enter a string: ")

histogram = {}

for char in text:
    if char in histogram:
        histogram[char] += 1
    else:
        histogram[char] = 1

print("Histogram:", histogram)
