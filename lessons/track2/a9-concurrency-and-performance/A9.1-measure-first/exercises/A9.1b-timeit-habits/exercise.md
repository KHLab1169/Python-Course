# timeit habits

Compare three ways to build a string from 100,000 pieces and explain the winner.

## Hints

- Write three functions that build the same string: one with += in a loop, one with "".join, one with io.StringIO. Assert they agree.
- Use timeit.repeat(fn, number=10, repeat=5) and keep the minimum, divided by number, for each.
- When you explain the result, note that CPython can sometimes extend a string in place for +=, which makes it less slow than theory predicts. Other Python implementations do not.

## Explanation

join wins because it measures the total length once and copies each piece once. += can create a new string on every step, which is quadratic in the worst case; CPython has an optimisation that often avoids this, but it is fragile and absent on PyPy. StringIO avoids the copying but pays for a method call per piece. Prefer join whenever you already have the pieces in a list. Times vary by machine.

## Checklist

- Compare three ways to build a string from 100,000 pieces and explain the winner
- An assert checks that all three functions build the same string
- Each time is the minimum of several repeats, and the explanation says why join wins
- The code is split into functions with clear names, and has no leftover debug prints
