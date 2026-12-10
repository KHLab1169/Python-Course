def dedupe(items):
    """Keep first-seen order. Works for any items, including lists (O(n^2))."""
    result = []
    for item in items:
        if item not in result:
            result.append(item)
    return result


def dedupe_hashable(items):
    """Fast O(n) version for hashable items such as numbers and strings."""
    return list(dict.fromkeys(items))


if __name__ == "__main__":
    assert dedupe([3, 1, 3, 2, 1]) == [3, 1, 2]
    assert dedupe([[1, 2], [3], [1, 2]]) == [[1, 2], [3]]
    assert dedupe_hashable(["b", "a", "b", "c", "a"]) == ["b", "a", "c"]
    print(dedupe([[1, 2], [3], [1, 2]]))