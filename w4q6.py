def perfect(n):
    sum = 0
    for i in range(1, n):
        if n % i == 0:
            sum += i

    if sum == n and n != 0:
        return "Perfect number"
    else:
        return "Not a perfect number"

num = int(input("Enter number: "))
print(perfect(num))
