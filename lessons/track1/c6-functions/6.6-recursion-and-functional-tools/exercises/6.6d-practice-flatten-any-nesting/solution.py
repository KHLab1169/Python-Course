def flatten(items):
    """Return the non-list values of a nested list, in order."""
    flat = []
    for item in items:
        if type(item) == list:
            flat.extend(flatten(item))
        else:
            flat.append(item)
    return flat
