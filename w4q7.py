def prime(n):
    if n <= 1:
        return "Not prime"

    for i in range(2, n):
        if n % i == 0:
            return "Not prime"

    return "Prime"

num = int(input("Enter number: "))
print("The number is ",prime(num))
