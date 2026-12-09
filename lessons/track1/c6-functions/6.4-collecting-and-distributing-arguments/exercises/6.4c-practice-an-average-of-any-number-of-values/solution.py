def average(*values, ndigits=None):
    """Return the mean of values, or None when there are none."""
    if not values:
        return None
    mean = sum(values) / len(values)
    return mean if ndigits is None else round(mean, ndigits)
