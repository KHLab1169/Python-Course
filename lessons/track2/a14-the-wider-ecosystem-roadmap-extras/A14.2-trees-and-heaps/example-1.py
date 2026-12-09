class Node:
    def __init__(self, value):
        self.value, self.left, self.right = value, None, None

def insert(root, value):
    if root is None:
        return Node(value)
    node = root
    while True:
        side = "left" if value < node.value else "right"
        child = getattr(node, side)
        if child is None:
            setattr(node, side, Node(value))
            return root
        node = child

def height(node):
    return 0 if node is None else 1 + max(height(node.left), height(node.right))

import random
values = list(range(1, 501))
shuffled = values[:]
random.Random(1).shuffle(shuffled)

balanced_ish, chain = None, None
for v in shuffled:
    balanced_ish = insert(balanced_ish, v)
for v in values:
    chain = insert(chain, v)
print("random order: height", height(balanced_ish))
print("sorted order: height", height(chain))