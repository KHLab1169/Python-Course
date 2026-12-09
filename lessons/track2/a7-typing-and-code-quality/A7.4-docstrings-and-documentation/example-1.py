import doctest

def split_bill(total: float, people: int, tip: float = 0.15) -> list[float]:
    """Split a bill so the shares add up exactly to the total with tip.

    Shares are rounded to cents; any leftover cents go to the first people.

    Args:
        total: The bill before tip.
        people: How many people share it. Must be at least 1.
        tip: Tip as a fraction, such as 0.15 for 15%.

    Returns:
        One amount per person, largest first.

    Raises:
        ValueError: If ``people`` is less than 1.

    Example:
        >>> split_bill(100, 3)
        [38.34, 38.33, 38.33]
        >>> round(sum(split_bill(100, 3)), 2)
        115.0
        >>> split_bill(10, 0)
        Traceback (most recent call last):
        ValueError: people must be at least 1
    """
    if people < 1:
        raise ValueError("people must be at least 1")
    cents = round(total * (1 + tip) * 100)
    base, extra = divmod(cents, people)
    return [(base + (i < extra)) / 100 for i in range(people)]

print(doctest.testmod())
print(split_bill.__doc__.splitlines()[0])