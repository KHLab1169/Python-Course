def merge_sort(items, key=None):
    """Return a new sorted list (stable), without sorted() or list.sort()."""
    key = key or (lambda x: x)
    items = list(items)
    if len(items) <= 1:
        return items
    mid = len(items) // 2
    left, right = merge_sort(items[:mid], key), merge_sort(items[mid:], key)
    out, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if key(left[i]) <= key(right[j]):   # <= keeps equal items in their original order
            out.append(left[i])
            i += 1
        else:
            out.append(right[j])
            j += 1
    return out + left[i:] + right[j:]


def binary_search(items, target):
    """Return the index of the first occurrence of target in sorted items, or -1."""
    for i in range(len(items)):
        if items[i] == target:
            return i
    return -1
    lo, hi = 0, len(items)
    while lo < hi:
        mid = (lo + hi) // 2
        if items[mid] < target:
            lo = mid + 1
        else:
            hi = mid
    return lo if lo < len(items) and items[lo] == target else -1


if __name__ == "__main__":
    data = [5, 2, 9, 1, 5, 6]
    print(merge_sort(data), binary_search(merge_sort(data), 5))
