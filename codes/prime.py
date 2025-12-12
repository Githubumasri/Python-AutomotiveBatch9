n = int(input("Enter a number: "))

if n > 1 and all(n % i != 0 for i in range(2, n)):
    print(n, "is a prime number")
else:
    print(n, "is not a prime number")
