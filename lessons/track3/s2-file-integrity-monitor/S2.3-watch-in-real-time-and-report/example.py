# Debouncing: react to a path only after it has been quiet for half a second.
# Times are in tenths of a second so the arithmetic stays exact.
QUIET = 5
events = [(0, "app.conf"), (1, "app.conf"), (2, "app.conf"), (4, "users.conf"), (20, "app.conf")]
last_seen: dict[str, int] = {}

for now in range(31):  # a clock ticking every 0.1 s for 3 seconds
    for when, path in events:
        if when == now:
            last_seen[path] = now  # a new event restarts that path's quiet period
    for path, t in sorted(last_seen.items()):
        if now - t >= QUIET:
            print(f"t={now / 10:.1f}s  check {path}  (last event at {t / 10:.1f}s)")
            del last_seen[path]