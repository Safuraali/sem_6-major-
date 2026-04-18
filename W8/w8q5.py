data = input("Enter text: ")

tokens = data.split()
print("Tokens:", tokens)

uppercase_text = data.upper()
print("Uppercase:", uppercase_text)

index_rules = data.find(input("Enter text to find: "))
print("Index :", index_rules)


contains_o = 'o' in data
print("Contains 'o':", contains_o)

sanitized = data.replace("!", "?")
print("Sanitized Text:", sanitized)
