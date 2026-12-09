def is_palindrome(text):
    """Return True if text reads the same backwards and forwards,
    ignoring upper and lower case, spaces and punctuation.

    >>> is_palindrome("racecar")
    True
    >>> is_palindrome("Racecar")
    True
    >>> is_palindrome("A man, a plan, a canal: Panama!")
    True
    >>> is_palindrome("python")
    False
    >>> is_palindrome("")
    True
    """
    letters = [ch.lower() for ch in text if ch.isalnum()]   # keep letters and digits only
    return letters == letters[::-1]                        # same list when reversed?


if __name__ == "__main__":
    import doctest
    result = doctest.testmod()
    if result.failed == 0:
        print(f"All {result.attempted} examples passed.")


# Step 1: with only the docstring and  pass  as the body, running the file printed
# a failure for every example, ending with:
# ***Test Failed*** 5 failures.
# Step 2: after writing the two real lines:
# All 5 examples passed.
