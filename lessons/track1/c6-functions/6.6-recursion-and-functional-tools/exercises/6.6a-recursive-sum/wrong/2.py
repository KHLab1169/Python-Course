def total(numbers):
    if not numbers:
        return 0
    return numbers[0] + total(numbers[1:])


def factorial(n):
    if n == 1:
        return 1
    return n * factorial(n - 1)


print(total([3, 5, 7]))
print(factorial(5))
