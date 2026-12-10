def to_number(text, default=None):
    try:
        return int(text)
    except ValueError:
        return default
