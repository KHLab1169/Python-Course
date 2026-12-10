# Parse events and apply rules

Turn raw log lines into typed events, then apply rules over sliding time windows. Thresholds live in a config file, not in code.

## Idea

The detector's core turns raw lines into **typed events**, then applies **rules over sliding time windows**. Parsing first: a small dataclass `Event(time, kind, ip, user)` produced by one function, `parse(line) -> Event | None`. Everything downstream works on events, never on raw text, so rules are easy to test and a new log format only needs a new parser.

Auth logs omit the year (`Nov 20 09:14:01`), so supply it from the file date or the current year, and handle the December-to-January rollover. Make timestamps timezone-aware if you will compare with other sources.

A **sliding window** answers "how many failures from this IP in the last 60 seconds?". Keep, per IP, a `deque` of recent failure times: append each new one, pop from the left while the oldest is older than the window, and compare the length with the threshold. Each event is added and removed once, so this is O(1) amortised per event and memory stays bounded. To avoid alert floods, a rule fires once and then stays quiet for that IP for a **cooldown** period.

Thresholds and windows belong in a **config file** (TOML, read with `tomllib`), validated at start-up, so the same code can be strict on a public server and relaxed at home.

## How

- `@dataclass(frozen=True) class Event: time: datetime; kind: str; ip: str; user: str`.
- `parse(line, year)` returns an Event or None; never raise on odd lines.
- Per-key `defaultdict(deque)`; append, evict old entries from the left, compare with the threshold.
- Cooldown: remember the last alert time per (rule, ip).
- Read thresholds with `tomllib`; validate types and ranges at start-up.

## Common mistakes

**Rules that read raw text.** Every format change breaks every rule. Parse into events once.

**Counting failures since the start of the file.** Use a time window, or every IP eventually looks like an attacker.

**Alerting on every event past the threshold.** Floods hide real problems. Add a cooldown.

## Key points

- Parse lines into typed events; rules work only on events.
- Sliding windows with a deque per IP: bounded memory, O(1) per event.
- Cooldowns prevent alert floods.
- Thresholds in a validated TOML config.
