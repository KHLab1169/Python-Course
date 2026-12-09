def make_counter(start=0, step=1):
    """Return a function that counts from start in steps of step."""
    value = start

    def counter():
        nonlocal value
        value += step
        return value

    return counter
