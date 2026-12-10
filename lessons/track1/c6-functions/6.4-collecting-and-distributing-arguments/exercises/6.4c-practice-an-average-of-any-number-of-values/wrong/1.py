def average(*values, ndigits=None):
    if not values:
        return None
    m = sum(values) / len(values)
    return round(m, ndigits) if ndigits else m
