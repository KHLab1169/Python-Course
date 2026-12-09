from collections import deque
from datetime import datetime, timedelta

WINDOW = timedelta(seconds=60)
THRESHOLD = 3
seen: deque[datetime] = deque()

times = ["21:00:00", "21:00:20", "21:01:30", "21:01:40", "21:01:45"]
for text in times:
    now = datetime.strptime(text, "%H:%M:%S")
    seen.append(now)
    while now - seen[0] > WINDOW:  # drop anything older than the window
        seen.popleft()
    flag = "  <-- threshold reached" if len(seen) == THRESHOLD else ""
    print(f"{text}  events in last 60 s: {len(seen)}{flag}")