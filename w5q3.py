def remove_nonalpha_at_odd(s):
    temp = ""
    for i in range(len(s)):
        if i % 2 != 0 and not s[i].isalpha():
            continue
        temp += s[i]
    return temp

def remove_even_index_chars(s):
    result = ""
    for i in range(len(s)):
        if i % 2 != 0: 
            result += s[i]
    return result


text = input("Enter string: ")
step1 = remove_nonalpha_at_odd(text)   
final_result = remove_even_index_chars(step1)  
print(final_result)
