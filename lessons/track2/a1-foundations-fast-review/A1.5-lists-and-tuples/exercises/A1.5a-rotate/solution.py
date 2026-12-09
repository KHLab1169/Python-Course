def rotate_right(items, k):
    if not items:
        return []
    k = k % len(items)          # 7 on a 5-item list becomes 2; -1 becomes 4
    return items[-k:] + items[:-k]


if __name__ == "__main__":
    data = [1, 2, 3, 4, 5]
    assert rotate_right(data, 2) == [4, 5, 1, 2, 3]
    assert rotate_right(data, 7) == [4, 5, 1, 2, 3]
    assert rotate_right(data, 0) == data
    assert rotate_right(data, -1) == [2, 3, 4, 5, 1]   # left by one
    assert rotate_right([], 3) == []
    assert data == [1, 2, 3, 4, 5]                     # original untouched
    print("rotate checks pass")