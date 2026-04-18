def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        
        while j >= 0 and key < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1
        
        arr[j + 1] = key
        
        print(f"After iteration {i}: {arr}")

n = int(input("Enter number of elements: "))
numbers = []
for i in range(n):
    num = int(input("Enter number: "))
    numbers.append(num)
print("List is:", numbers)

print("Original List:", numbers)

insertion_sort(numbers)

print("Sorted List:", numbers)
