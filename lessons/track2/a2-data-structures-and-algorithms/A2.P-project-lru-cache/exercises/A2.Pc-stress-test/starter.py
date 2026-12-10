# Your 2.Pb classes are provided as lru.py
from lru import LinkedLRU, OrderedLRU


class NaiveLRU:
    """Obviously correct O(n) version: a list of [key, value] pairs, oldest first."""
    def __init__(self, capacity):
        pass
    def get(self, key, default=None):
        pass
    def put(self, key, value):
        pass
    def keys(self):
        pass


def run(cache, ops):
    """ops: list of ('g' or 'p', key, value). Return (results_of_gets, cache.keys())."""
    pass
