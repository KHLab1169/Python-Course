# Watch in real time and report

React to changes as they happen and produce readable reports.

## Idea

A scheduled scan (every hour, via cron or a systemd timer) catches changes eventually; **real-time** monitoring catches them within seconds. Operating systems can notify a program when files change: inotify on Linux, FSEvents on macOS, ReadDirectoryChangesW on Windows. The `watchdog` library wraps all three behind one interface: an `Observer` watches folders and calls your handler's `on_created`, `on_modified`, `on_deleted` and `on_moved` methods.

Raw events are noisy. Saving one file in an editor can produce a burst: create a temporary file, write it several times, rename it over the original. Reacting to each event would re-hash the file five times and send five alerts. **Debouncing** solves it: record the time of the latest event per path, and only process a path once it has been quiet for a short period (say half a second). Then hash it and compare with the baseline, so a file that was saved without real changes produces nothing.

Finally, **reports**. Collect changes into a readable summary: grouped by severity (a changed `sudoers` matters more than a changed `motd`), with old and new values, timestamps and the host name, written as text for people and JSON for other tools. Keep a scheduled full scan alongside real-time events, because notifications can be missed (buffer overflows, the monitor being down).

## How

- `watchdog`: `Observer().schedule(handler, path, recursive=True)`, `observer.start()`.
- Debounce: `last_event[path] = now`; process paths quiet for ≥ 0.5 s.
- After debouncing, re-hash and compare with the baseline; ignore no-op saves.
- Severity from the policy (critical paths list); group the report by severity.
- Keep a periodic full scan as a safety net.

## Common mistakes

**Alerting on every raw event.** One save becomes five alerts. Debounce.

**Trusting events alone.** A changed timestamp is not a changed file. Re-hash after debouncing.

**Real-time only.** Missed notifications mean missed changes. Keep a scheduled full scan.

## Key points

- OS file notifications (via watchdog) give real-time detection.
- Debounce bursts; re-hash and compare before alerting.
- Reports grouped by severity, in text and JSON.
- A periodic full scan backs up the event stream.
