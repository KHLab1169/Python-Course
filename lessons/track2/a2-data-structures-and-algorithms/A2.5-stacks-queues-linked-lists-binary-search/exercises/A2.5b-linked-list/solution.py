# A tiny class is used for the node; module 4 covers classes properly.
class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def append(self, value):              # O(1) thanks to the tail reference
        node = Node(value)
        if self.head is None:
            self.head = self.tail = node
        else:
            self.tail.next = node
            self.tail = node
        self.size += 1

    def find(self, value):                # O(n); returns the index or -1
        index, node = 0, self.head
        while node:
            if node.value == value:
                return index
            index, node = index + 1, node.next
        return -1

    def remove(self, value):              # O(n) to find, O(1) to unlink
        prev, node = None, self.head
        while node:
            if node.value == value:
                if prev is None:
                    self.head = node.next
                else:
                    prev.next = node.next
                if node is self.tail:
                    self.tail = prev
                self.size -= 1
                return True
            prev, node = node, node.next
        return False

    def reverse(self):                    # O(n), no extra memory
        prev, node = None, self.head
        self.tail = self.head
        while node:
            node.next, prev, node = prev, node, node.next
        self.head = prev

    def to_list(self):
        out, node = [], self.head
        while node:
            out.append(node.value)
            node = node.next
        return out


# Cost compared with a Python list:
#   append at end   O(1) both
#   insert at front O(1) linked list, O(n) list
#   index access    O(n) linked list, O(1) list
#   find by value   O(n) both

if __name__ == "__main__":
    ll = LinkedList()
    for x in [1, 2, 3, 4]:
        ll.append(x)
    assert ll.find(3) == 2 and ll.find(9) == -1
    assert ll.remove(4) and ll.tail.value == 3
    assert ll.remove(1) and ll.to_list() == [2, 3]
    ll.append(5)
    ll.reverse()
    assert ll.to_list() == [5, 3, 2] and ll.tail.value == 2
    print(ll.to_list(), "size", ll.size)