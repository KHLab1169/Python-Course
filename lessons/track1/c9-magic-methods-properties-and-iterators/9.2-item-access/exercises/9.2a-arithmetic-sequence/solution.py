class ArithmeticSequence:
    def __init__(self, start=0, step=1):
        self.start = start
        self.step = step
        self.changed = {}                 # positions the user has overridden

    def _check(self, key):
        if not isinstance(key, int):
            raise TypeError("position must be a whole number")
        if key < 0:
            raise IndexError("this sequence has no negative positions")

    def __getitem__(self, key):
        self._check(key)
        if key in self.changed:
            return self.changed[key]
        return self.start + key * self.step

    def __setitem__(self, key, value):
        self._check(key)
        self.changed[key] = value


seq = ArithmeticSequence(1, 2)        # 1, 3, 5, 7, 9, ...
print(seq[0], seq[1], seq[4])         # 1 3 9
seq[4] = 100
print(seq[4], seq[5])                 # 100 11
print(seq[1_000_000])                 # 2000001, computed instantly