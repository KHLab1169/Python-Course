# Pin the bug report with @example

The starter has format_duration(seconds), which turns 3725 into "1h2m5s", and parse_duration(text), which turns it back. Negative durations are an error: format_duration raises ValueError for them.

Write a Hypothesis test, test_round_trip, checking that parse_duration(format_duration(seconds)) == seconds for durations of zero or more. It must pass on the correct functions, and catch three broken versions: one that formats zero as an empty string, one that loses the seconds when there are hours, and one with the bug from this report:

"A duration of exactly one year, 31,536,000 seconds, doesn't survive the round trip."

Random generation will almost never hit that exact number, so make sure your test always tries it.

## Hints

- Generate only valid durations: st.integers(min_value=0, ...) is better than assume(seconds >= 0), because nothing gets thrown away.
- @example(31_536_000), placed above @given, makes that value run every time, before the generated ones.
- The round-trip property catches the other two bugs by itself, as long as zero and large values are possible.

## Explanation

The property finds the bugs you didn't know about; @example locks in the one you did. A regression test written this way documents the bug report right next to the property, and Hypothesis runs it first on every run. Keeping negative numbers out in the strategy, instead of with assume, means every one of the generated examples is a useful one.
