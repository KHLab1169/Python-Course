class Countdown:
    def __init__(self, start):
        self.current = start

    def __next__(self):
        if self.current < 1:
            raise StopIteration
        value = self.current
        self.current -= 1
        return value


c = Countdown(3)
print(next(c), next(c), next(c))
