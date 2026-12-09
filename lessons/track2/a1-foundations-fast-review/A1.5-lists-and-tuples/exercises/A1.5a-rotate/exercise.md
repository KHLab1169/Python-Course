# Rotate

Rotate a list right by k positions without importing anything. Handle k larger than the length and negative k.

## Hints

- Rotating right by k means the last k items move to the front.
- Two slices joined with + do it: the tail items[-k:] followed by the head items[:-k].
- Reduce k with k % len(items) first. That handles k larger than the length and negative k, but guard against an empty list.

## Explanation

The modulo turns any k into a shift between 0 and len-1, and Python's % always returns a non-negative result for a positive divisor. When k is 0, items[-0:] is the whole list and items[:-0] is empty, so no special case is needed. Without the empty check, % len(items) would divide by zero.
