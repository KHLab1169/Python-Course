# Examples for I3.4

## Worked example: Rendering benchmark rows as a Markdown table

GitHub renders this as a table in the README, so the benchmark script can write its results straight into the file reviewers read.

## Example 1: Aggregating benchmark runs into a Markdown table

Medians with ranges show both typical results and their variability across runs, and the baseline column shows what the loop adds over a single prompt. The table also tells the honest story: the agent excels on pure functions and struggles on time- and I/O-dependent code, which the failure analysis then explains.

## Example 2: An excerpt from a step log, used as the README's example transcript

The transcript shows the mechanism working: the agent reads the missing lines, writes a test for the uncovered branch (passing the guard because it uses a fixed date and a real assertion), then uses the surviving mutant to discover and test the boundary at exactly 100. It turns the abstract design into something a reviewer can follow.
