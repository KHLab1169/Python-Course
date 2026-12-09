def factorial(n):
    if n <= 1:                  # base case
        return 1
    return n * factorial(n - 1)  # smaller problem

def total_size(item):
    """Add up sizes in a nested structure of folders (lists) and files (numbers)."""
    if type(item) == int:       # a file: the base case
        return item
    return sum(total_size(child) for child in item)

print(factorial(5))
print(total_size([10, [20, 5, [1, 1]], 3]))

def search(items, target, low=0, high=None):
    """Binary search in a sorted list; returns the index or -1."""
    if high is None:
        high = len(items) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if items[mid] == target:
        return mid
    if items[mid] < target:
        return search(items, target, mid + 1, high)
    return search(items, target, low, mid - 1)

primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
print(search(primes, 19), search(primes, 4))