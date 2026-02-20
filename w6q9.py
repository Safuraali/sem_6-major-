numbers = list(map(int, input("Enter numbers separated by space: ").split()))
numbers.sort()
for i in range(len(numbers) - 1):
    if numbers[i + 1] != numbers[i] + 1:
        print("List is Not consecutive")
        break
else:
    print("List is Consecutive")
