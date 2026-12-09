def average(numbers):
    """Return the average of a list of numbers, or 0 for an empty list.

    >>> average([2, 4, 6])
    4.0
    >>> average([5])
    5.0
    >>> average([])
    0
    """
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)

if __name__ == "__main__":
    import doctest
    print(doctest.testmod())     # runs every >>> example in this file
