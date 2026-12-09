# Roman numerals

Tests first, converting in both directions.

## Hints

- Start with the smallest case, to_roman(1) == "I", and make it pass in the simplest way. Then add 3, then 4. Each new test forces one change.
- Once you have handled 4 and 9 by hand, a table of value and symbol pairs from 1000 down to 1, including 900, 400, 90, 40, 9 and 4, removes all the special cases.
- For from_roman, add a symbol's value unless the next symbol is larger, in which case subtract it. To reject forms like IIII, convert the result back and compare.

## Explanation

The pair table turns conversion into a greedy loop: take the largest value that fits, as many times as it fits. Parsing uses the one subtraction rule, and checking to_roman(total) == s is a cheap way to reject every non-canonical input at once. The final test checks all 3,999 numbers in both directions, so the parametrized cases mostly serve as documentation.

## Checklist

- Tests first, converting in both directions
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
