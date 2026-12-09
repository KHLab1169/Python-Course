def to_number(text, default=None):
    try:
        return float(text)
    except ValueError:
        return default
