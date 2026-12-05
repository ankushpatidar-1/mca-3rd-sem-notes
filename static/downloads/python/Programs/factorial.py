def factorial(n):
    if n < 0:
        raise ValueError("Use a nonnegative integer")
    if n == 0:
        return 1
    return n * factorial(n - 1)

print(factorial(4))
