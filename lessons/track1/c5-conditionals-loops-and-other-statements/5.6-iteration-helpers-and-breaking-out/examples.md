# Examples for 5.6

## Worked example: Pairing, counting and stopping early

zip stops at the end of the shortest sequence. continue skips the rest of this pass; break ends the whole loop.

## Example 1: enumerate, zip and sorted

`zip(scores, names)` makes (score, name) pairs, `sorted(..., reverse=True)` puts the best first, and `enumerate` numbers them from 1. The second loop shows the default start of 0. `zip` stops at the shorter input, so the 4 is dropped.

## Example 2: break, continue and else

`continue` skips the glitch, and `break` stops at the alarm, so the first loop's `else` does not run. The second loop never breaks, so its `else` reports that nothing was found.
