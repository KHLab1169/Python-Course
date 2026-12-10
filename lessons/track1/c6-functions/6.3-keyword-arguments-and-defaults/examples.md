# Examples for 6.3

## Worked example: Naming arguments and giving defaults

Parameters with defaults can be left out. Arguments passed by name can come in any order, but they must come after the positional ones.

## Example 1: Defaults for the common case

The first call uses every default. Keyword arguments let the third call change only `decimals` and the fourth set two options in any order. Notice the nested `{decimals}` inside the format spec: f-strings allow that.

## Example 2: Keyword arguments and calling mistakes

Named arguments can come in any order and skip the ones whose default is fine. Passing more values than there are parameters is a TypeError. The last call puts a positional argument after a keyword one, which is a SyntaxError before the function even runs.

## Example 3: Defaults are made once: the mutable default trap

`add_bad` keeps reusing the single default list created when the `def` ran, so the second call still contains "a" (both prints show the same list). `add_good` uses `None` as the default and makes a new list on each call.
