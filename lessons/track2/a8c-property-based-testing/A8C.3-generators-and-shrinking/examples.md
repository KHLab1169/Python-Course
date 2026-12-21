# Examples for A8C.3

## Worked example: Composable generators with edge bias

The integer generator returned a boundary value about one draw in ten, so the extremes showed up in a few dozen draws. The list generator reused it for each element, and both took the seeded rng, so the same seed always produced the same values.

## Example 1: Shrinking a failing list

The property failed on a long, noisy list. The shrinker removed elements and moved numbers towards zero, keeping each step only while the list still failed, and ended with a list of two items where every one-step simplification passes.
