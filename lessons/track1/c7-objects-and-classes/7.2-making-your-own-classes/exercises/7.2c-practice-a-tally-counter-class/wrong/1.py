class Tally:
    value = 0
    def __init__(self, start=0):
        Tally.value = start
    def add(self, n=1):
        if n >= 0:
            Tally.value += n
        return Tally.value
    def reset(self):
        Tally.value = 0
