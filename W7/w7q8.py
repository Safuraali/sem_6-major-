list1 = list(map(int, input("Enter first list elements: ").split()))
list2 = list(map(int, input("Enter second list elements: ").split()))

merged_list = list1 + list2
merged_list.sort()

print("Sorted Merged List:", merged_list)
