class Tally:
    """A counter that only goes up, until it is reset."""

    def __init__(self, start=0):
        self.value = start

    def add(self, n=1):
        if n >= 0:              # a negative amount is refused
            self.value += n
        return self.value

    def reset(self):
        self.value = 0
