class Countdown:
    def __init__(self, n):
        self.current = n
    def __iter__(self):
        return self
    def __next__(self):
        if self.current < 0:
            raise StopIteration
        v = self.current
        self.current -= 1
        return v
