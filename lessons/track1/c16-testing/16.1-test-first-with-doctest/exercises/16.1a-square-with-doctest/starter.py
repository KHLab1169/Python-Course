def square(x):
    """Return x multiplied by itself.

    >>> square(2)
    4
    """
    return x * 2   # wrong on purpose: add more examples, watch one fail, then fix this


if __name__ == "__main__":
    import doctest
    doctest.testmod()
