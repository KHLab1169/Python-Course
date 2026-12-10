class History(list):
    """A list that keeps only the most recent `limit` items."""
    def __init__(self, limit):
        super().__init__()
        self.limit = limit

    def append(self, item):
        super().append(item)
        if len(self) > self.limit:
            del self[0]

h = History(3)
for page in ["home", "news", "sport", "weather", "home"]:
    h.append(page)
print(h, len(h), h.count("home"))

class Squares:
    """Squares 0, 1, 4, 9 ... worked out on demand, never stored."""
    def __getitem__(self, i):
        if i < 0:
            raise IndexError("no negative squares")
        return i * i

sq = Squares()
print(sq[12], 49 in sq)