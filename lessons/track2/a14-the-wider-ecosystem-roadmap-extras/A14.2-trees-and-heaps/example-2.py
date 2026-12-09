import heapq, itertools

counter = itertools.count()
queue = []

def add(priority, task):
    heapq.heappush(queue, (priority, next(counter), task))

add(2, {"name": "send report"})
add(1, {"name": "restart worker"})
add(2, {"name": "rotate logs"})
add(0, {"name": "page on-call"})

while queue:
    priority, _, task = heapq.heappop(queue)
    print(priority, task["name"])