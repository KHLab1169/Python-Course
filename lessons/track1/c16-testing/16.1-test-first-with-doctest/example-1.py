def initials(full_name):
    """Return the capitalised initials of a name.

    >>> initials("ada king lovelace")
    'AKL'
    >>> initials("  grace   hopper ")
    'GH'
    >>> initials("")
    ''
    """
    return "".join(word[0].upper() for word in full_name.split())

import doctest
result = doctest.testmod(verbose=False)
print(result)