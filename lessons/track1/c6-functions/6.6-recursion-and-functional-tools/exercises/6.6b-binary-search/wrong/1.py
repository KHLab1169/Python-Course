def search(items, target):
    lower, upper = 0, len(items) - 1
    while lower <= upper:
        middle = (lower + upper) // 2
        if items[middle] == target:
            return middle
        if target < items[middle]:
            upper = middle - 1
        else:
            lower = middle + 1
    return None


print(search([2, 5, 8, 12, 16, 23, 38, 56, 72, 91], 23))
