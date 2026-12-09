# Examples for 1.1

## Worked example: Expressions and print at the prompt

When you type an expression at the >>> prompt, the interpreter shows its value right away. print() shows text without the quotes, which is what your programs will use once you save them in files.

## Example 1: The interpreter as a calculator

Each expression is worked out and its value shown. `print` can take several things separated by commas and puts a space between them. Brackets work as in maths: they decide what is done first.

## Example 2: Reading an error message

The first line is a typo, so Python raises a NameError: it has never heard of a name called prnt. The second shows that Python waits with `...` when a bracket is still open, so a line can continue. The last raises a ZeroDivisionError. In every case the last line of the error tells you what happened.
