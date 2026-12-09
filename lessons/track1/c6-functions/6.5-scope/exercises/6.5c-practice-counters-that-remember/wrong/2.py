def make_counter(start=0, step=1):
    value = start
    def counter():
        return value + step
    return counter
