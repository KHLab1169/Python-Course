QUIET = 5                                    # tenths of a second

events = [                                   # (time in tenths, path, event)
    (0, "sshd_config.swp", "created"), (1, "sshd_config.swp", "modified"), (2, "sshd_config.swp", "modified"),
    (3, "sshd_config", "moved_to"), (3, "sshd_config.swp", "deleted"),
    (20, "sudoers", "modified"), (22, "sudoers", "modified"), (24, "sudoers", "modified"),
    (40, "motd", "modified"),
]

last_seen, processed = {}, []
def tick(now):
    for path, t in sorted(last_seen.items()):
        if now - t >= QUIET:
            processed.append((now, path))
            del last_seen[path]

i = 0
for now in range(0, 60):
    while i < len(events) and events[i][0] == now:
        _, path, kind = events[i]
        if not path.endswith(".swp"):        # editor temp files are ignored by policy
            last_seen[path] = now
        i += 1
    tick(now)

print(f"{len(events)} raw events -> {len(processed)} checks:")
for now, path in processed:
    print(f"  at {now / 10:.1f}s check {path}")