import heapq
from collections import deque

tasks = []
heapq.heappush(tasks, (3, "water plants"))
heapq.heappush(tasks, (1, "fix the leak"))
heapq.heappush(tasks, (2, "pay bills"))
while tasks:
    priority, task = heapq.heappop(tasks)
    print(priority, task)

scores = [72, 95, 61, 88, 99, 54, 91]
print("top 3:", heapq.nlargest(3, scores))

recent = deque(maxlen=3)
for page in ["home", "news", "sport", "weather"]:
    recent.append(page)
print(list(recent))
recent.appendleft("start")
print(list(recent), recent.popleft())