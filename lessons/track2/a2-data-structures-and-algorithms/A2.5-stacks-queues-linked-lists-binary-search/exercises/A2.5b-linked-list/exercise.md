# Linked list

Build a singly linked list with append, find, remove and reverse. Compare costs with list operations.

## Hints

- Each node holds a value and a reference to the next node; the list keeps a head (and a tail so append is O(1)).
- remove needs the node before the target, so walk with two references, prev and current, and update tail if you remove the last node.
- To reverse, walk once and point each node's next at the previous node, then swap head and tail.

## Explanation

Linked lists trade fast index access for cheap insertion and removal once you hold a node. The bugs almost always live at the edges: an empty list, removing the head, and removing the tail without updating the tail reference. The reverse uses tuple assignment so all three references move in one step.
