##n = list(map(int, input("Enter numbers: ").split()))
##for i in range(len(n)):
##    for j in range(len(n)- 1):
##        if n[j] > n[j + 1]:
##            n[j], n[j + 1] = n[j + 1], n[j]
##
##print("Sorted List:", n)
##
##if len(n) >= 2:
##    print("Second Largest Number:", n[-2])
##else:
##    print("List must contain at least two elements.")

nums = list(map(int, input("Enter numbers: ").split()))
for i in range(len(nums)):
    nums[i]=int(nums[i])
n=len(num)
    for i in range(n- 1):
        for j in range(n-1-i):
            if nums[j] > nums[j + 1]:
            nums[j], nums[j + 1] = nums[j + 1], nums[j]

print("Sorted List:", n)

if n >= 2:
    largest=nums[-1]
    for i in range(n-2,-1,-1):
        if nums[i]<largest:
            print("second largest unique number:",nums[i])
            break
        else:
            print(" No Second Largest Unique Number Exists"])
else:
    print("List must contain at least two elements.")
