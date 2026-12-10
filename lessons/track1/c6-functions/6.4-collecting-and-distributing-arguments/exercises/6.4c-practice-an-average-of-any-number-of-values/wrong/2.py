def average(*values, ndigits=None):
    m = sum(values) / max(1, len(values))
    return m if ndigits is None else round(m, ndigits)
