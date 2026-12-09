def average(numbers):
    """Average of a list of numbers.

    >>> average([2, 4, 6])
    4.0
    >>> average([1, 2])
    1.5
    """
    return sum(numbers) // len(numbers)

import doctest, io, contextlib
report = io.StringIO()
with contextlib.redirect_stdout(report):
    result = doctest.testmod()
# show the report without the separator lines and the file path (which differs per computer)
print("\n".join(line for line in report.getvalue().splitlines() if line.strip() and not line.startswith(("*", "File"))))
print(result)