# --- README.md ---
# intrusion-watch

Flags suspicious patterns in **your own** SSH and nginx logs: repeated failed logins,
many usernames tried from one address, and bursts of 401/403/404 responses.
It can analyse old logs or follow a live log and send alerts to Slack or Discord.

![CI](https://github.com/YOUR-USER/intrusion-watch/actions/workflows/ci.yml/badge.svg)

## Quick start

```bash
pip install git+https://github.com/YOUR-USER/intrusion-watch
intrusion-watch report sample_logs/auth.log sample_logs/access.log --config iwatch.toml
```

```text
IP               ALERTS  FIRST SEEN           LAST SEEN            RULES
203.0.113.7           2  2026-11-03 21:14:01  2026-11-03 21:14:16  brute_force, spraying
198.51.100.77         1  2026-11-03 21:17:00  2026-11-03 21:17:22  error_burst

28 events, 3 alerts, 2 lines skipped
```

Live mode:

```bash
export IWATCH_WEBHOOK="https://hooks.slack.com/services/..."
intrusion-watch watch /var/log/auth.log --config iwatch.toml
```

## How it works

```mermaid
flowchart LR
    A[Log file] --> B[follow: tail -F with rotation]
    B --> C[parser: line to Event]
    C --> D[RuleEngine: sliding windows per IP]
    D --> E[AlertSink: allowlist + cooldown]
    E --> F[Console]
    E --> G[Slack / Discord webhook]
```

| Rule | Default threshold |
|---|---|
| `brute_force` | 5 failed logins from one IP in 60 s |
| `spraying` | 4 distinct usernames from one IP in 5 min |
| `error_burst` | 10 responses with 401/403/404 to one IP in 60 s |

All thresholds and the allowlist live in `iwatch.toml`.

## Testing

`pytest -q` runs unit tests for each part plus end-to-end tests that replay an attack
into a copy of the sample logs. CI runs ruff, mypy and pytest on Python 3.12 and 3.13.

## Limitations

- Reports and alerts only; it never blocks traffic.
- Syslog lines have no year, so pass `--year` when analysing old logs.
- Thresholds are per IP, so a slow, distributed attempt can stay under them.

## License

MIT

# --- CV bullets ---
# - Built intrusion-watch, a Python CLI that parses SSH and nginx logs and flags brute-force
#   logins, username spraying and error bursts with configurable sliding-window rules;
#   [N] pytest tests and GitHub Actions CI (ruff, mypy, pytest) on every push.
# - Added live monitoring with log-rotation handling and deduplicated Slack/Discord alerts,
#   reducing repeat alerts by [X]% on replayed attack logs.