# Examples for A8C.5

## Worked example: A hand-rolled model-based test

The cache forgot to remove a key from its fast lookup table on delete, so a get after a delete returned the old value. No single call is wrong on its own; the random sequences found the put, delete, get pattern within a few runs, and the report lists the exact steps.

## Example 1: The same idea with a Hypothesis state machine

This one needs Hypothesis, so run it on your computer. Each rule is an operation, the invariant compares the real object with the model after every step, and when it fails, Hypothesis shrinks the sequence: the report shows the shortest list of steps that still breaks it.
