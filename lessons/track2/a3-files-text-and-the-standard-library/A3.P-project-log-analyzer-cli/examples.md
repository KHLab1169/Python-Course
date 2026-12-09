# Examples for A3.P

## Worked example: The shape of a streaming analysis

Every statistic in the project is a counter updated once per line. That is what lets the tool handle a log larger than your RAM.

## Example 1: Parsing access-log lines into records

One compiled regex with named groups pulls out every field, then types are converted: a real aware datetime, integer status and size (with "-" meaning zero). A broken line gives None instead of an exception, so the caller can count and skip it.

## Example 2: The streaming pipeline and the report

Records flow from the generator straight into the counters, so memory use does not depend on the log size. The report is a plain dictionary, ready to print as a table or as JSON for other tools, and the malformed line was counted rather than crashing the run.
