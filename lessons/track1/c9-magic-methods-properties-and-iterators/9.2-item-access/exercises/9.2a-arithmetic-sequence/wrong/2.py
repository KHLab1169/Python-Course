class ArithmeticSequence:
    def __init__(self, start=0, step=1):
        self.start = start
        self.step = step
        self.changed = {}

    def __getitem__(self, key):
        return self.start + key * self.step

    def __setitem__(self, key, value):
        self.changed[key] = value


seq = ArithmeticSequence(1, 2)
print(seq[0], seq[1], seq[4])
