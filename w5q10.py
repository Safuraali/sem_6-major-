s = input("Enter text: ").lower()
vowels = "aeiou"
v = []
c = []

for ch in s:
    if ch.isalpha():
        if ch in vowels:
            v.append(ch)
        else:
            c.append(ch)

print("Vowels:", v, "Count:", len(v))
print("Consonants:", c, "Count:", len(c))
