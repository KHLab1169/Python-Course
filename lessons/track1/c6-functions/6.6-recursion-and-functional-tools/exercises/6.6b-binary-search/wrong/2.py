def search(items, target, lower=0, upper=None):
    if upper is None:
        upper = len(items) - 1
    if lower > upper:
        return None
    middle = (lower + upper) // 2
    if items[middle] == target:
        return middle
    if target < items[middle]:
        return search(items, target, middle + 1, upper)
    return search(items, target, lower, middle - 1)


print(search([2, 5, 8, 12, 16, 23, 38, 56, 72, 91], 23))
