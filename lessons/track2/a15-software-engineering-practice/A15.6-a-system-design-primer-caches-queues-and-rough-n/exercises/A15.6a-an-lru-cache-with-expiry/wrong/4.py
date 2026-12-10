from collections import OrderedDict


class LRUCache:
    """Keeps at most `capacity` items; drops the least recently used, and items older than ttl."""

    def __init__(self, capacity, ttl=None):
        if capacity < 1:
            raise ValueError("capacity must be at least 1")
        self.capacity, self.ttl = capacity, ttl
        self.items = OrderedDict()      # key -> (value, time stored)
        self.hits = self.misses = 0

    def get(self, key, now=0):
        entry = self.items.get(key)
        if entry is not None and self.ttl is not None and now - entry[1] >= self.ttl:
            del self.items[key]
            entry = None
        if entry is None:
            self.misses += 1
            return None
        self.items[key] = (entry[0], now)
        self.items.move_to_end(key)
        self.hits += 1
        return entry[0]

    def put(self, key, value, now=0):
        self.items[key] = (value, now)
        self.items.move_to_end(key)
        if len(self.items) > self.capacity:
            self.items.popitem(last=False)

    def __len__(self):
        return len(self.items)

    def hit_rate(self):
        total = self.hits + self.misses
        return self.hits / total if total else 0.0
