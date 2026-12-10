# Examples for A7.4

## Worked example: A Google-style docstring with a doctest

The Examples section is real code that doctest runs. help(clamp) shows the same text, and tools like mkdocstrings turn it into a reference page.

## Example 1: A Google-style docstring with doctests that run

The docstring tells a reader everything needed to call the function correctly, including the rounding rule and the error. Its three examples ran as tests and passed, so the documentation is guaranteed to match the code. `help(split_bill)` would show the same text.

## Example 2: A README skeleton that answers the first questions

A stranger learns what it is, how to install it and what using it looks like before reading any code. The "Why" section states the one behaviour that makes the project worth using, and the development section shows how to run the tests.
