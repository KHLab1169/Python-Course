from collections import defaultdict, deque
from dataclasses import dataclass
from datetime import datetime, timedelta

@dataclass(frozen=True)
class Event:
    time: datetime
    kind: str
    ip: str

class BruteForceRule:
    def __init__(self, threshold=5, window=60, cooldown=300):
        self.threshold, self.window, self.cooldown = threshold, timedelta(seconds=window), timedelta(seconds=cooldown)
        self.recent = defaultdict(deque)
        self.last_alert = {}

    def feed(self, event):
        if event.kind != "failed":
            return None
        times = self.recent[event.ip]
        times.append(event.time)
        while times and event.time - times[0] > self.window:
            times.popleft()
        if len(times) >= self.threshold:
            last = self.last_alert.get(event.ip)
            if last is None or event.time - last > self.cooldown:
                self.last_alert[event.ip] = event.time
                return f"{event.time:%H:%M:%S} brute-force from {event.ip}: {len(times)} failures in {self.window.seconds}s"
        return None

t0 = datetime(2026, 11, 20, 9, 0, 0)
events = [Event(t0 + timedelta(seconds=s), "failed", "203.0.113.9") for s in (0, 5, 9, 14, 18, 22, 25)]
events += [Event(t0 + timedelta(seconds=s), "failed", "198.51.100.4") for s in (0, 70, 140)]   # slow, spread out
events += [Event(t0 + timedelta(seconds=400), "failed", "203.0.113.9") for _ in range(5)]      # back after cooldown
rule = BruteForceRule()
for e in sorted(events, key=lambda e: e.time):
    if alert := rule.feed(e):
        print(alert)