def rotate_right(items, k):
    if not items:
        return []
    for _ in range(k % len(items)):
        items.insert(0, items.pop())   # move the last item to the front
    return items


if __name__ == "__main__":
    data = [1, 2, 3, 4, 5]
    assert rotate_right(data, 2) == [4, 5, 1, 2, 3]
    assert rotate_right(data, 7) == [4, 5, 1, 2, 3]
    assert rotate_right(data, 0) == data
    assert rotate_right(data, -1) == [2, 3, 4, 5, 1]   # left by one
    assert rotate_right([], 3) == []
    assert data == [1, 2, 3, 4, 5]                     # original untouched
    print("rotate checks pass")
