n = int(input("enter number: "))
if n < 0:
    print("Invalid input")
elif n == 0 or n == 1:
    print("Not a prime number")

else:
    is_prime = True
    first_factor = None

    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            is_prime = False
            first_factor = i
            break

    if is_prime:
        print("Prime number")
    else:
        print(first_factor)
