# Examples for A6.P

## Worked example: How a small utility library is laid out

In the project you write utilz.py as a normal file. Keep each utility small, give it a docstring, and list the public names in __all__.

## Example 1: Lazy helpers with doctests that run

Every function documents itself with examples, including the empty case and the error message, and `doctest.testmod` ran all six and reported no failures. Note the doctest for an exception: only the first and last traceback lines are needed. The validation happens before any work, so a bad size fails at once.

## Example 2: retry with exponential backoff and a pipe

Each failure doubled the wait (0.01, 0.02, 0.04 seconds), the standard exponential backoff that avoids hammering a struggling service; on the last attempt the original exception is re-raised unchanged. `pipe` composes small functions into one, reading in the order they run.
