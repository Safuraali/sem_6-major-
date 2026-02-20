s = input("Enter sentence: ").lower()
words = s.replace(",", "").replace("!", "").split()
d = {}

for w in words:
    if w in d:
        d[w] += 1
    else:
        d[w] = 1

print(d)
