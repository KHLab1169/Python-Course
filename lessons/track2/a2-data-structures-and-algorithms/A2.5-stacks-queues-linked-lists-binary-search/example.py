from collections import deque

history = []          # a list used as a stack: append and pop at the end
doc = ""
for edit in ["Hello", ", world", "!!!"]:
    history.append(doc)
    doc += edit
print(doc)
doc = history.pop()
print("undo ->", doc)
doc = history.pop()
print("undo ->", doc)

jobs = deque(["resize.png", "send-email"])   # a queue: first in, first out
jobs.append("backup-db")
while jobs:
    print("processing", jobs.popleft())