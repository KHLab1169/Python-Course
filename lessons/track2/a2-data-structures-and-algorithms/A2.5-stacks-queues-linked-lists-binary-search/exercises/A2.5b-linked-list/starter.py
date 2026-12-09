class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, value):
        pass

    def find(self, value):
        """Return the index of value, or -1."""
        pass

    def remove(self, value):
        """Remove the first match. Return True if something was removed."""
        pass

    def reverse(self):
        pass

    def to_list(self):
        """Return the values as a Python list."""
        pass
