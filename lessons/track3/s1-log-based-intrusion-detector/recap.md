# Recap: Log-based intrusion detector

## Summary

- Parsed two real log formats into typed events with regular expressions and dataclasses, counting bad lines instead of crashing.
- Detected repeated failed logins, username spraying and error bursts with per-IP sliding windows built on collections.deque.
- Followed a live log like tail -F, surviving rotation and truncation by watching the file's inode and size.
- Sent deduplicated alerts to the console and Slack or Discord webhooks, with an allowlist for your own addresses.
- Proved it with unit tests, replayed-attack end-to-end tests and GitHub Actions running ruff, mypy and pytest.

## Functions

| Call | What it does |
| --- | --- |
| re (named groups) | Extract IP, user, path and status from log lines |
| dataclasses | Frozen Event, Alert and Config types |
| collections.deque | Sliding time windows per IP address |
| tomllib | Thresholds and allowlist from iwatch.toml |
| os.stat / os.fstat | Detect log rotation and truncation by inode and size |
| threading.Event | Stop the follower cleanly in tests |
| ipaddress | Allowlist whole networks such as a home subnet |
| urllib.request | Post JSON alerts to a webhook |
| argparse subcommands | report and watch commands |
| pytest fixtures and parametrize | Isolated sample logs and threshold boundary tests |
| GitHub Actions | Lint, type-check and test on every push |

## Next

S2 builds a file integrity monitor, moving from watching what happens to your server to proving what changed on it.

## Explore further

- Add a journald reader (journalctl -o json) so it works on systems without auth.log.
- Export alert counts as Prometheus metrics and graph them in Grafana.
- Add GeoIP lookups to the report using a local MaxMind database.
- Write rules in TOML instead of Python, so users can add their own patterns.
- Ship a systemd unit file and document running it as a service.

## Repository

intrusion-watch

## For your CV

- Built intrusion-watch, a Python CLI that parses SSH and nginx logs and flags brute-force logins, username spraying and error bursts with configurable sliding-window rules; [N] pytest tests and GitHub Actions CI (ruff, mypy, pytest).
- Added live monitoring with log-rotation handling and deduplicated Slack/Discord webhook alerts, reducing repeat alerts by [X]% on replayed attack logs.
