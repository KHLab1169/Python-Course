class Countdown:
    """A hand-written iterator: __iter__ returns self, __next__ gives values."""
    def __init__(self, start):
        self.current = start

    def __iter__(self):
        return self

    def __next__(self):
        if self.current <= 0:
            raise StopIteration
        self.current -= 1
        return self.current + 1


def countdown(start):
    """The same thing as a generator: yield replaces all the bookkeeping."""
    while start > 0:
        yield start
        start -= 1


print(list(Countdown(3)))
print(list(countdown(3)))

# Generators pipe together lazily: nothing runs until you ask for values.
evens = (n for n in countdown(10) if n % 2 == 0)
squares = (n * n for n in evens)
print(next(squares), next(squares))
