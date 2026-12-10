from collections import OrderedDict


class LRUCache:
    """Keeps at most `capacity` items; drops the least recently used, and items older than ttl."""

    def __init__(self, capacity, ttl=None):
        self.capacity, self.ttl = capacity, ttl

    def get(self, key, now=0):
        pass

    def put(self, key, value, now=0):
        pass
