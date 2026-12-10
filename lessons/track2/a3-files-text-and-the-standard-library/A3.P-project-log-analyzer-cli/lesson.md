# Project: log analyzer CLI

A tool you would actually run on a server.

## Idea

The project is a **log analyzer**: a command-line tool you could actually run on a server. Given one or more web-server access logs, it reports the number of requests, the status code breakdown, the most requested paths, the busiest minutes and the error rate, with options to filter by time range or status and to output JSON for other tools.

It brings the whole module together. **Regular expressions** parse each line into fields; **datetime** handles timestamps; **pathlib** and streaming file reads handle large files and globs; **Counter** aggregates; **argparse** provides the interface; **logging** reports skipped lines and progress; **JSON** gives machine-readable output.

Design it as a pipeline of small functions: `read_lines(paths)` yields lines from every file, `parse(line)` returns a record or None, `filter_records(records, ...)` applies the options, and `summarise(records)` builds the report. Generators connect them, so memory stays flat however big the logs are, and each stage can be tested alone. Malformed lines are counted and logged at DEBUG level, never fatal: real logs always contain surprises.

## How

- Parse the Common Log Format with one compiled regex with named groups.
- Convert the timestamp with `strptime(..., "%d/%b/%Y:%H:%M:%S %z")`.
- Chain generators: read → parse → filter → summarise.
- Aggregate with `Counter` for statuses, paths and minutes.
- Options: `--since`, `--status`, `--top N`, `--json`; exit 1 if no file could be read.

## Common mistakes

**Reading whole files into lists.** Server logs can be gigabytes. Stream them through generators.

**Crashing on the first odd line.** Count and skip malformed lines, and log them at DEBUG.

**Mixing parsing, filtering and printing.** Separate stages are testable and reusable.

## Key points

- A regex with named groups parses each line; convert types right away.
- Generators chain read → parse → filter → summarise with flat memory use.
- Counter does the aggregation; JSON output serves other tools.
- argparse and logging make it a real, scriptable tool.
