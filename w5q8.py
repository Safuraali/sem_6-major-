def reverse_words(s):
    words = s.split(" ")
    reversed_words = []

    for word in words:
        rev = ""               
        for char in word:
            rev = char + rev      
        reversed_words.append(rev)

    return " ".join(reversed_words)


s = input("enter the string:")
print("reversed string :",reverse_words(s))

  
