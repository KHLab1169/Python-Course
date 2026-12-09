def fibs(n):
    """Return a list of the first n Fibonacci numbers.

    Each number is the sum of the two before it: 0, 1, 1, 2, 3, 5, ...
    """
    result = [0, 1]                            # the first two numbers
    while len(result) < n:                     # keep going until we have n of them
        result.append(result[-1] + result[-2])
    return result[:n]                          # the slice also handles n = 0 or 1

print(fibs(10))
print(fibs(1))
help(fibs)    # shows the docstring