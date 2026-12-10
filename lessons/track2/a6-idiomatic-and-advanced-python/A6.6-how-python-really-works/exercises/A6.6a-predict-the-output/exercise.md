# Predict the output

Predict, then run, ten snippets on aliasing, default arguments, is vs == and late-binding closures.

## Hints

- For each snippet, write your prediction as a comment before running anything.
- Ask two questions each time: is this a new object or the same one? Is it mutated or rebound?
- Closures look up variables when called, not when defined. That is the key to the lambda-in-a-loop snippet.

## Explanation

Most surprises come from one of three things: two names for one mutable object, defaults evaluated once at def time, and closures reading variables at call time. Augmented assignment mutates mutable objects but rebinds immutable ones, which is why snippets 1 and 2 differ.

## Checklist

- Predict
- Run, ten snippets on aliasing, default arguments, is vs == and late-binding closures
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
