# Examples for S1.1

## Worked example: Pull fields out of a log line with named groups

groupdict() gives you a ready-made dictionary, and the optional (?:invalid user )? group lets one pattern handle both real and non-existent usernames. Lines that do not match return None, which you must handle rather than assume.

## Example 1: Recognising the event types in an auth log

Each event type gets one named-group pattern, and lines that match nothing (the cron job) are explicitly ignored rather than causing errors. The "invalid user" form of a failed password is folded into the same pattern with an optional group. These sample lines go straight into `tests/data/` as fixtures.

## Example 2: The rules, written before the code

Writing the rules as a table with thresholds, plus explicit cases that must not fire, gives you the specification and the test plan at once. The "must not fire" list is what keeps false positives low, which is what decides whether anyone would actually run the tool.
