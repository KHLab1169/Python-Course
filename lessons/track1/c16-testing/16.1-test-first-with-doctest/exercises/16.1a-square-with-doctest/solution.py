def square(x):
    """Return x multiplied by itself.

    >>> square(2)
    4
    >>> square(3)
    9
    >>> square(-4)
    16
    >>> square(1.5)
    2.25
    """
    return x * x


if __name__ == "__main__":
    import doctest
    result = doctest.testmod()          # prints a report only when something fails
    if result.failed == 0:
        print(f"All {result.attempted} examples passed.")


# Step 1: the first version was wrong on purpose:  return x * 2
# square(2) passed by luck (2 * 2 == 2 + 2), but running python square.py showed:
# File "square.py", line 6, in __main__.square
# Failed example:
#     square(3)
# Expected:
#     9
# Got:
#     6
# ...
# ***Test Failed*** 3 failures.
#
# Step 2: fixing it to  return x * x  gives:
# All 4 examples passed.
