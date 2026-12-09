def safe_average(items):
    good = []
    for item in items:
        try:
            good.append(float(item))
        except ValueError:
            pass
    return round(sum(good) / len(good), 2)
