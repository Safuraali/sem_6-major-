def binary_search(arr, target):
    low = 0
    high = len(arr) - 1
    
    while low <= high:
        mid = (low + high) // 2
        
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
            
    return -1
n = int(input("Enter number of Book IDs: "))
book_ids = []

for i in range(n):
    book_id = int(input("Enter Book ID: "))
    book_ids.append(book_id)

print("Book IDs:", book_ids)

book_ids.sort()

print("Sorted Book IDs:", book_ids)

target = int(input("Enter Book ID to search: "))

result = binary_search(book_ids, target)

if result != -1:
    print("Book ID found at index:", result)
else:
    print("Book ID not found")
