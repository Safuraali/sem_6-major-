text = input("Enter text:\n")
lines = text.split('\n')

for line in lines:
    print(line.lstrip())

