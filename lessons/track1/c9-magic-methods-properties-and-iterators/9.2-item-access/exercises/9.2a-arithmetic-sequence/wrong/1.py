class ArithmeticSequence:
    def __init__(self, start=0, step=1):
        self.values = [start + i * step for i in range(1000)]

    def __getitem__(self, key):
        return self.values[key]

    def __setitem__(self, key, value):
        self.values[key] = value


seq = ArithmeticSequence(1, 2)
print(seq[0], seq[1], seq[4])
