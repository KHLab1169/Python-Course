class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class BST:
    """A binary search tree of unique values."""

    def __init__(self, values=()):
        self.root = None
        self.size = 0
        for v in values:
            self.insert(v)

    def insert(self, value):
        """Add value; return False if it was already there."""
        if self.root is None:
            self.root = Node(value)
            self.size = 1
            return True
        node = self.root
        while True:
            if value == node.value:
                return False
            side = "left" if value < node.value else "right"
            child = getattr(node, side)
            if child is None:
                setattr(node, side, Node(value))
                self.size += 1
                return True
            node = child

    def __contains__(self, value):
        node = self.root
        while node is not None:
            if value == node.value:
                return True
            node = node.left if value < node.value else node.right
        return False

    def __len__(self):
        return self.size

    def __iter__(self):
        stack, node = [], self.root
        while stack or node is not None:
            while node is not None:
                stack.append(node)
                node = node.left
            node = stack.pop()
            yield node.value
            node = node.right

    def height(self):
        def h(node):
            return -1 if node is None else 1 + max(h(node.left), h(node.right))
        return h(self.root)

    def min(self):
        if self.root is None:
            raise ValueError("min() of an empty tree")
        node = self.root
        while node.left is not None:
            node = node.left
        return node.value

    def max(self):
        if self.root is None:
            raise ValueError("max() of an empty tree")
        node = self.root
        while node.right is not None:
            node = node.right
        return node.value


if __name__ == "__main__":
    t = BST([5, 3, 8, 1, 4])
    print(list(t), len(t), t.height(), 4 in t)
