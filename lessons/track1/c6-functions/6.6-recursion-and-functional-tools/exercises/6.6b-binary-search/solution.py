def search(items, target, lower=0, upper=None):
    """Return the position of target in the sorted list items, or None."""
    if upper is None:                  # first call: search the whole list
        upper = len(items) - 1
    if lower > upper:                  # nothing left to search
        return None
    middle = (lower + upper) // 2
    if items[middle] == target:
        return middle
    if target < items[middle]:         # target can only be in the left half
        return search(items, target, lower, middle - 1)
    return search(items, target, middle + 1, upper)   # otherwise the right half

numbers = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
print(search(numbers, 23))
print(search(numbers, 2))
print(search(numbers, 91))
print(search(numbers, 7))