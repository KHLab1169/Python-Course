class Node:
    def __init__(self, value, next=None):
        self.value, self.next = value, next

head = None
for v in [3, 2, 1]:
    head = Node(v, head)                      # insert at the front: O(1)
node, values = head, []
while node:
    values.append(node.value)
    node = node.next
print(values)

def binary_search(a, target):
    lo, hi, steps = 0, len(a), 0
    while lo < hi:
        steps += 1
        mid = (lo + hi) // 2
        if a[mid] < target:
            lo = mid + 1
        else:
            hi = mid
    found = lo < len(a) and a[lo] == target
    return (lo if found else -1), steps

data = list(range(0, 2000, 2))
print(binary_search(data, 1234), binary_search(data, 1235), binary_search(data, 0))