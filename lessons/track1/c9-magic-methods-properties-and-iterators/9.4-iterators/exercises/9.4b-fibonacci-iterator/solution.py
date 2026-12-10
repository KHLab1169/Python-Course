class Fibonacci:
    """An endless iterator over 0, 1, 1, 2, 3, 5, 8, ..."""

    def __init__(self):
        self.current, self.following = 0, 1

    def __iter__(self):
        return self

    def __next__(self):
        value = self.current
        self.current, self.following = self.following, self.current + self.following
        return value


small = []
for number in Fibonacci():
    if number > 1000:
        break                     # the iterator would go on forever
    small.append(number)

print(small)
print("First one over 1000:", number)