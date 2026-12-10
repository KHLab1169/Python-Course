class PowersOfTwo:
    def __init__(self, limit):
        self.limit = limit
        self.value = 1

    def __iter__(self):
        return self                 # an iterator returns itself

    def __next__(self):
        if self.value > self.limit:
            raise StopIteration     # tells the for loop to stop
        current = self.value
        self.value *= 2
        return current


for n in PowersOfTwo(100):
    print(n, end=" ")
print()
print(list(PowersOfTwo(20)))
numbers = iter([10, 20])
print(next(numbers), next(numbers))