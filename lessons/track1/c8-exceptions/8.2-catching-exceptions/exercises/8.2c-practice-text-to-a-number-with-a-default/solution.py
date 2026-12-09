def to_number(text, default=None):
    """Return text as an int, else a float, else default."""
    try:
        return int(text)
    except ValueError:
        pass
    try:
        return float(text)
    except ValueError:
        return default
