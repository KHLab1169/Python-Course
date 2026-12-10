# lru.py -- two LRU caches with the same interface.
# (Classes are previewed here; module 4 covers them in depth.)
from collections import OrderedDict


class OrderedLRU:
    """LRU cache built on OrderedDict."""

    def __init__(self, capacity):
        if capacity < 1:
            raise ValueError("capacity must be at least 1")
        self.capacity = capacity
        self.data = OrderedDict()

    def get(self, key, default=None):
        if key not in self.data:
            return default
        self.data.move_to_end(key)          # now the most recently used
        return self.data[key]

    def put(self, key, value):
        if key in self.data:
            self.data.move_to_end(key)
        self.data[key] = value
        if len(self.data) > self.capacity:
            self.data.popitem(last=False)   # evict the least recently used

    def keys(self):
        return list(self.data)              # oldest -> newest


class _Node:
    __slots__ = ("key", "value", "prev", "next")

    def __init__(self, key=None, value=None):
        self.key, self.value = key, value
        self.prev = self.next = None


class LinkedLRU:
    """LRU cache built on a dict plus a doubly linked list with sentinels."""

    def __init__(self, capacity):
        if capacity < 1:
            raise ValueError("capacity must be at least 1")
        self.capacity = capacity
        self.map = {}                       # key -> node
        self.head, self.tail = _Node(), _Node()   # oldest after head, newest before tail
        self.head.next, self.tail.prev = self.tail, self.head

    def _unlink(self, node):
        node.prev.next, node.next.prev = node.next, node.prev

    def _push_newest(self, node):
        node.prev, node.next = self.tail.prev, self.tail
        self.tail.prev.next = node
        self.tail.prev = node

    def get(self, key, default=None):
        node = self.map.get(key)
        if node is None:
            return default
        self._unlink(node)
        self._push_newest(node)
        return node.value

    def put(self, key, value):
        node = self.map.get(key)
        if node is not None:
            node.value = value
            self._unlink(node)
        else:
            node = _Node(key, value)
            self.map[key] = node
            if len(self.map) > self.capacity:
                oldest = self.head.next
                self._unlink(oldest)
                del self.map[oldest.key]
        self._push_newest(node)

    def keys(self):
        out, node = [], self.head.next
        while node is not self.tail:
            out.append(node.key)
            node = node.next
        return out


if __name__ == "__main__":
    for cls in (OrderedLRU, LinkedLRU):
        c = cls(2)
        c.put("a", 1)
        c.put("b", 2)
        assert c.get("a") == 1          # a is now newest
        c.put("c", 3)                   # evicts b
        assert c.get("b") is None
        c.put("a", 10)                  # update keeps size, refreshes a
        assert c.keys() == ["c", "a"] and c.get("a") == 10
        print(cls.__name__, "passes")