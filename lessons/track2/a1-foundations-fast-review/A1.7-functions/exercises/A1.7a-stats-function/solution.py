def stats(numbers):
    """Return (minimum, maximum, mean, median) of a non-empty list."""
    if not numbers:
        raise ValueError("stats() needs at least one number")
    ordered = sorted(numbers)
    n = len(ordered)
    mid = n // 2
    if n % 2 == 1:
        median = ordered[mid]
    else:
        median = (ordered[mid - 1] + ordered[mid]) / 2
    return ordered[0], ordered[-1], sum(ordered) / n, median


if __name__ == "__main__":
    low, high, mean, median = stats([7, 1, 4, 10])
    print(low, high, mean, median)
    assert stats([7, 1, 4, 10]) == (1, 10, 5.5, 5.5)
    assert stats([3]) == (3, 3, 3.0, 3)
    try:
        stats([])
    except ValueError as err:
        print("error:", err)