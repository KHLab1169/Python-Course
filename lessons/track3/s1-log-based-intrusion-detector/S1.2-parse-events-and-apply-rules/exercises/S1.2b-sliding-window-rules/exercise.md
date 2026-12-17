# Sliding-window rules

Build a rules engine with per-IP sliding windows (collections.deque) for repeated failed logins, many usernames per address and error-response bursts. Read thresholds from a TOML file.

Use these names: `Config.from_toml(path)` reads the thresholds, and `RuleEngine(config).run(events)` returns the alerts, each with a `rule` and an `ip`. The events are those of S1.2a, plus `status` for `http`. The rules and their settings are `brute_force` (`max_failures`), `spraying` (`max_users`) and `error_burst` (`max_errors`, `statuses`). Each is a table in the TOML file and has its own `window_seconds`. Failed logins are the kinds `ssh_failed` and `ssh_invalid_user`.

## Hints

- Keep one Window per IP for each rule in a defaultdict, and evict old items each time you add one.
- Alert when the count becomes equal to the threshold, not greater than it, so a long attack produces one alert per window instead of one per line.
- For spraying, compare the number of distinct usernames before and after adding the new event, and alert only on the crossing.

## Explanation

Each rule only ever looks at a handful of recent items per address, so the engine stays fast on huge logs. Thresholds come from TOML with defaults, so users tune behaviour without touching code. The test on the sample logs pins down the exact set of alerts, which protects you when you refactor. A common mistake is processing events out of order; run() sorts them first.

## Checklist

- Build a rules engine with per-IP sliding windows (collections.deque) for repeated failed logins, many usernames per address and error-response bursts
- Each rule alerts once when its count reaches the threshold, not once per line after it
- Old entries drop out of the window, so slow failures never alert
- Read thresholds from a TOML file
- pytest passes on a fresh clone
- The code is split into functions with clear names, and has no leftover debug prints
