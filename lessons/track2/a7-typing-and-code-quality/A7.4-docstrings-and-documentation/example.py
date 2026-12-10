def clamp(value: float, low: float, high: float) -> float:
    """Limit a value to the range [low, high].

    Args:
        value: The number to limit.
        low: The smallest allowed result.
        high: The largest allowed result.

    Returns:
        value, or the nearest bound if it falls outside the range.

    Raises:
        ValueError: If low is greater than high.

    Examples:
        >>> clamp(15, 0, 10)
        10
        >>> clamp(-2.5, 0, 10)
        0
    """
    if low > high:
        raise ValueError("low must not exceed high")
    return max(low, min(value, high))


import doctest
print(doctest.testmod())
