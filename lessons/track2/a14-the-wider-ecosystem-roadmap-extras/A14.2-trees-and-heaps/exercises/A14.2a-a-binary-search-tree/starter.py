class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class BST:
    """A binary search tree of unique values."""

    def __init__(self, values=()):
        self.root = None

    def insert(self, value):
        """Add value; return False if it was already there."""
        pass
