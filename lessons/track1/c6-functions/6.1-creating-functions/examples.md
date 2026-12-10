# Examples for 6.1

## Worked example: Defining and calling functions

def only creates the function; nothing runs until you call it with parentheses. return sends a value back to the caller. The string right under def is the docstring, which help() and __doc__ show.

## Example 1: Returning instead of printing

Because `fahrenheit` returns its answer, the caller can store it, compare it and print it however it likes. `show_fahrenheit` only prints, so its result is `None` and cannot be used in a calculation. The docstring is stored on the function itself.

## Example 2: return ends the function early

`return` inside the loop stops searching as soon as the answer is found. A function can return the result of a whole condition, which is `True` or `False`. The comprehension then keeps only the leap years.
