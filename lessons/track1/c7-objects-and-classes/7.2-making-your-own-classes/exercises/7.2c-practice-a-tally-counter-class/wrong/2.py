class Tally:
    def __init__(self, start=0):
        self.value = start
    def add(self, n=1):
        self.value += n
        return self.value
    def reset(self):
        self.value = 0
