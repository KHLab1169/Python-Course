import doctest

def split_tips(total_cents, hours):
    """Split tips by hours worked; leftover cents go to the longest shifts.

    Args:
        total_cents: the tips to share, in cents.
        hours: hours worked by each person.

    Returns:
        A list of cents per person that adds up to total_cents.

    >>> split_tips(1000, [4, 4, 2])
    [400, 400, 200]
    >>> split_tips(100, [1, 1, 1])
    [34, 33, 33]
    >>> sum(split_tips(997, [3, 5, 8]))
    997
    """
    shares = [total_cents * h // sum(hours) for h in hours]
    order = sorted(range(len(hours)), key=lambda i: -hours[i])
    for i in order[: total_cents - sum(shares)]:
        shares[i] += 1
    return shares

result = doctest.testmod(verbose=False)
print(f"doctest ran {result.attempted} examples, {result.failed} failed")
print(split_tips.__doc__.splitlines()[0])
