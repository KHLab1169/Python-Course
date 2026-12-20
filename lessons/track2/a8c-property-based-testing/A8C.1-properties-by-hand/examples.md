# Examples for A8C.1

## Worked example: A property checked on 300 inputs

The deduplicating function kept the first copy of each item, and every generated list satisfied all three properties, so the loop found no counterexample. Running the same check on a version built with set() found one quickly: a set loses the original order.

## Example 1: Why one property isn't enough

A "sort" that always returns an empty list passes the sortedness property on every input. Adding the same-items property catches it at once, on the first non-empty list.

## Example 2: Generators that reach the bug

The bug only shows with a repeated value. Lists of large random numbers almost never repeat a value, so 300 of them found nothing; lists drawn from a small range found it in a few tries.
