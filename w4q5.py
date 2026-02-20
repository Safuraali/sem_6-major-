def digit_sum(n):
    sum = 0
    for d in n:
        sum += int(d)
    return sum

num = input("Enter transaction ID (number): ")
print("Sum of digits =", digit_sum(num))

