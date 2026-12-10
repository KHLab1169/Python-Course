def sizes(things):
    return [f"{type(t).__name__}: {len(t) - 1}" for t in things]
