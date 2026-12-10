# Watch live and alert

Follow a log file as it grows, keep working through log rotation, and send alerts to the console and a webhook without repeating the same alert every second.

## Idea

A detector earns its keep by running **continuously**: following the log as new lines are written, like `tail -f`. The basic loop opens the file, seeks to the end, and repeatedly reads any new complete lines, sleeping briefly when there are none. Keep partial lines in a buffer until their newline arrives.

Logs are **rotated**: at some point `app.log` is renamed to `app.log.1` and a fresh, empty `app.log` is created (or the file is truncated in place). A naive follower keeps reading the old renamed file forever and misses everything new. Detect rotation by comparing the file's **inode** (`os.stat(path).st_ino`) with the one you opened, and notice truncation when the file becomes smaller than your read position; in both cases reopen and start from the beginning of the new file.

Alerts go to the console and to a **webhook** (an HTTP POST of JSON to Slack, Discord, ntfy or your own endpoint). Network calls fail, so send with a timeout and never let a failed webhook crash the detector: log the error and carry on. Combined with the per-rule cooldown, the result is one clear message per incident instead of a stream every second.

## How

- Open, `seek(0, os.SEEK_END)`, loop: read new lines, buffer partial ones, sleep 0.5–1 s when idle.
- Rotation: `os.stat(path).st_ino != current_inode` → reopen; truncation: size < position → seek to 0.
- Handle the file briefly not existing during rotation.
- Webhook: `requests.post(url, json=payload, timeout=5)`; catch and log failures.
- Test the follower with a temporary file you write to, rename and truncate.

## Common mistakes

**Reading the whole file every second.** Wasteful and re-alerts old events. Track your position.

**Ignoring rotation.** The detector silently watches an old file. Compare inodes.

**Letting a webhook error crash the loop.** Catch, log and continue.

## Key points

- Follow the file from its end, buffering partial lines.
- Detect rotation by inode and truncation by size; reopen and continue.
- Alerts to console and webhook with timeouts; failures never stop the detector.
- Cooldowns turn incidents into one message each.
