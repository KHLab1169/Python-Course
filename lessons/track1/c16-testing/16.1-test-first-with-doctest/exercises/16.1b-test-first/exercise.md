# Test first

Write the doctests for is_palindrome first, watch them fail, then write the function.

## Hints

- Decide what counts as a palindrome before writing any code: does case matter? spaces? punctuation? Write one example for each decision.
- Put those examples in the docstring under def is_palindrome(text): with just pass as the body, run doctest, and watch every one fail.
- Then write the body: keep only the characters where ch.isalnum() is true, lower them, and compare the list with its reverse.

## Explanation

Writing the examples first forced the decisions about case, spaces and punctuation, and the failing run proved the tests can actually fail. The empty string is a useful edge case to think about; here it counts as a palindrome, and the test records that decision.
