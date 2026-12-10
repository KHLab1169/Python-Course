# Sliding-window rules

Build a rules engine with per-IP sliding windows (collections.deque) for repeated failed logins, many usernames per address and error-response bursts. Read thresholds from a TOML file.

## Hints

- Keep one Window per IP for each rule in a defaultdict, and evict old items each time you add one.
- Alert when the count becomes equal to the threshold, not greater than it, so a long attack produces one alert per window instead of one per line.
- For spraying, compare the number of distinct usernames before and after adding the new event, and alert only on the crossing.

## Explanation

Each rule only ever looks at a handful of recent items per address, so the engine stays fast on huge logs. Thresholds come from TOML with defaults, so users tune behaviour without touching code. The test on the sample logs pins down the exact set of alerts, which protects you when you refactor. A common mistake is processing events out of order; run() sorts them first.

## Checklist

- Build a rules engine with per-IP sliding windows (collections.deque) for repeated failed logins, many usernames per address and error-response bursts
- Read thresholds from a TOML file
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
- pytest passes on a fresh clone
