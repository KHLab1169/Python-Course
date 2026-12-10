# A binary search tree

Complete the class BST (a Node class with value, left and right is given).

Specification:
- BST(values=()) starts empty (root is None) and inserts each of values in order.
- insert(value) adds a new Node: smaller values go to the left, larger to the right. It returns True when the value was added and False when it was already there (duplicates are ignored).
- value in tree (__contains__) walks down from the root; len(tree) is the number of values.
- Iterating gives the values in sorted order (left subtree, node, right subtree).
- height() is the number of nodes on the longest path from the root: 0 when empty, 1 for a single node.
- min() and max() return the smallest and largest value and raise ValueError on an empty tree.

Example: BST([5, 3, 8, 1, 4]) iterates as [1, 3, 4, 5, 8], has height 3, and tree.root.left.value is 3.

Edge case: inserting 1, 2, 3, 4, 5 in order makes a chain of height 5, which is why balanced trees exist.

## Hints

- insert: if the tree is empty, the new Node is the root. Otherwise walk down from the root, going left when value < node.value and right when it is larger, until the child on that side is None.
- Return False as soon as you meet an equal value, and keep a counter for len().
- Iterate in order with a recursive generator (yield from the left subtree, yield the value, yield from the right) or with an explicit stack; height is 0 for None and 1 + max(left height, right height) otherwise.

## Explanation

Every comparison sends the search to one side, so lookup and insert cost O(height): about log2(n) for a balanced tree, but n for a chain built from sorted input. That is why real libraries use self-balancing trees (red-black, AVL) or a different structure: Python's dict and set are hash tables, and the sortedcontainers package uses sorted lists. In-order traversal visits left, node, right, so it gives sorted output for free.
