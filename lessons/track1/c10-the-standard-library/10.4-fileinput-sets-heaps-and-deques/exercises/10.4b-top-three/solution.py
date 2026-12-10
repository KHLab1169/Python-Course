import heapq
from collections import deque

numbers = [42, 7, 19, 3, 88, 25, 61, 11]
print("Three smallest:", heapq.nsmallest(3, numbers))
print("Three largest: ", heapq.nlargest(3, numbers))

recent = deque(maxlen=5)          # holds at most five items
for number in range(1, 9):
    recent.append(number)         # once full, the oldest item is dropped
print("Last five added:", list(recent))