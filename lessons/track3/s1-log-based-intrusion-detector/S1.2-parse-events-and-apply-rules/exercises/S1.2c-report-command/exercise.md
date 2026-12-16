# Report command

Add intrusion-watch report LOGFILE that prints flagged addresses ranked by number of alerts, with first and last seen times.

Do the counting in `summarize(alerts, events)`. Each alert has an ip and a rule, each event an ip and a time. It returns a list of objects with ip, alerts (how many), first_seen and last_seen, which are the times of the first and last event of that address.

## Hints

- Group alerts by IP in a dictionary of small Offender objects, then make a second pass over the events to fill first and last seen.
- Sort by number of alerts descending, then by IP, so the output is stable and the worst offender is on top.
- Return exit code 1 when anything was flagged: cron and CI can then act on the result without parsing text.

## Explanation

Separating summarize() from format_table() keeps the logic testable without capturing output. Meaningful exit codes turn the report into a building block for scripts. On the sample logs it prints 203.0.113.7 with two alerts (brute_force, spraying) above 198.51.100.77 with one (error_burst), and "28 events, 3 alerts, 2 lines skipped". Reusing one variable name for two types is the mypy error this code avoids by naming the second one found.

## Checklist

- Add intrusion-watch report LOGFILE that prints flagged addresses ranked by number of alerts, with first and last seen times
- Addresses are sorted by alerts, then by IP, so the order is stable
- The exit code is 1 when anything was flagged, and 0 otherwise
- pytest passes on a fresh clone
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
