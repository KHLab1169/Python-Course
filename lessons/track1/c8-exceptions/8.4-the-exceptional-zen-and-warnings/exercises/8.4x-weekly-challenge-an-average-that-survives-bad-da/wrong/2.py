def safe_average(items):
    good = []
    for item in items:
        try:
            good.append(float(item))
        except ValueError:
            return 0
    if not good:
        raise ValueError("no valid numbers")
    return round(sum(good) / len(good), 2)
