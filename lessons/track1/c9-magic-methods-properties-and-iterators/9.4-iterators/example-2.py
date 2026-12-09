class Fibonacci:
    """Fibonacci numbers, as many as you ask for."""
    def __init__(self):
        self.a, self.b = 0, 1

    def __iter__(self):
        return self

    def __next__(self):
        value = self.a
        self.a, self.b = self.b, self.a + self.b
        return value

fib = Fibonacci()
for n in fib:
    if n > 100:
        break
    print(n, end=" ")
print()
print("next after the loop:", next(fib))

from itertools import islice
print(list(islice(Fibonacci(), 10)))