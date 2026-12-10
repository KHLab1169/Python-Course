# Examples for A2.4

## Worked example: Counting the work

Ten times more data means a hundred times more work for the nested loops, but only ten times more for the set version. That growth rate is what Big-O describes.

## Example 1: Watching growth by counting steps

Each tenfold increase in n multiplies the nested-loop steps by about a hundred, the signature of O(n²), while the single pass grows tenfold, O(n). Counting steps shows the shape of the growth without any timing noise.

## Example 2: The right container, measured

Membership in a list scans every item, so it slows as the list grows, while a set lookup jumps straight to the item. `bisect` finds a position in a sorted list by halving the range each step: about 19 steps for over 300,000 items. Timings vary per computer, so only the comparisons are printed.
