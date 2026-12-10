import heapq

tasks = []
heapq.heappush(tasks, (2, "write tests"))
heapq.heappush(tasks, (1, "fix the outage"))
heapq.heappush(tasks, (3, "update the README"))
heapq.heappush(tasks, (1, "answer the on-call page"))
while tasks:
    priority, name = heapq.heappop(tasks)
    print(priority, name)

response_ms = [120, 85, 940, 230, 60, 1210, 310, 75, 880]
print("slowest three:", heapq.nlargest(3, response_ms))
print("fastest two:", heapq.nsmallest(2, response_ms))
