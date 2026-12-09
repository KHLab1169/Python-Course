# Recap: File integrity monitor

## Summary

- Designed a validated TOML policy that says which folders to protect, which attributes matter and what to ignore.
- Hashed files in chunks with SHA-256 and recorded size, permissions, owner and modification time in a deterministic baseline.
- Compared scans with the baseline to report added, removed and modified files, with attribute-level detail.
- Signed the baseline with HMAC so edits to it are detected, with the key kept in an environment variable.
- Watched folders in real time with watchdog and debouncing, and produced Markdown reports and webhook alerts.

## Functions

| Call | What it does |
| --- | --- |
| hashlib.sha256 | Content fingerprints, read in 64 KiB chunks |
| hmac / hmac.compare_digest | Sign the baseline and verify it safely |
| os.stat / stat.S_IMODE | Size, permission bits, owner and times |
| pathlib.rglob / fnmatch | Walk folders and apply ignore patterns |
| tomllib | Load the protection policy |
| json (canonical form) | Deterministic, signable baseline files |
| watchdog | File-system events for real-time checks |
| threading | Debouncer lock and stoppable watch loop |
| urllib.request | Webhook alerts for high-priority folders |
| pytest monkeypatch / tmp_path | Test secrets and files in isolation |
| GitHub Actions matrix | Run tests on Linux and macOS |

## Next

S3 turns to source code: finding leaked secrets and vulnerable dependencies before they reach your repositories.

## Explore further

- Store the baseline somewhere the monitored machine cannot write, such as an S3 bucket with object lock.
- Add a scheduled check with a systemd timer and send a daily all-clear message.
- Track Linux extended attributes and capabilities as extra checks.
- Add an approve command that accepts expected changes into a new signed baseline, with a reason logged.
- Compare your results with AIDE on the same folder and document the differences.

## Repository

integrity-guard

## For your CV

- Built integrity-guard, a Python file integrity monitor that hashes protected folders, stores an HMAC-signed baseline and reports added, removed and modified files with attribute-level detail; [N] pytest tests, CI on Linux and macOS.
- Added real-time monitoring with watchdog and debouncing, Markdown reports and webhook alerts for high-priority folders, detecting test changes within [X] seconds.
