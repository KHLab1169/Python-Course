def total(numbers):
    """Add up a list recursively."""
    if not numbers:                          # base case: an empty list adds up to 0
        return 0
    return numbers[0] + total(numbers[1:])   # first item plus the total of the rest

def factorial(n):
    """Return n! = n * (n-1) * ... * 1, with 0! = 1."""
    if n == 0:                               # base case
        return 1
    return n * factorial(n - 1)

print(total([3, 5, 7]))
print(total([]))
print(factorial(5))
print(factorial(0))