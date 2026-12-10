def safe_average(items):
    """Average the items that are numbers; raise ValueError if there are none."""
    good = []
    for item in items:
        try:
            value = float(item)
        except ValueError:
            continue
        else:
            good.append(value)
    if not good:
        raise ValueError("no valid numbers")
    return round(sum(good) / len(good), 2)
