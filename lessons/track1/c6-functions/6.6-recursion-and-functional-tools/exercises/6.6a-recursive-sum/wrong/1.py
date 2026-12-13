def total(numbers):
    return sum(numbers)


def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)


print(total([3, 5, 7]))
print(factorial(5))
