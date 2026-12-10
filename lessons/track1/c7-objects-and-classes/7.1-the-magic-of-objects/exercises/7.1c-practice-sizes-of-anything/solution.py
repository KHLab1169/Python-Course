def sizes(things):
    """Describe each object as 'typename: length'."""
    result = []
    for thing in things:
        result.append(f"{type(thing).__name__}: {len(thing)}")
    return result
