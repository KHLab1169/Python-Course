# Examples for 8.2

## Worked example: Different failures, different messages

Each except clause handles one kind of problem. as err gives you the exception object, whose text is the original message. When an error happens inside try, Python skips the rest of the try block and jumps to the matching except.

## Example 1: Keep asking until the input is valid

`int(text)` raises a ValueError for "twelve" and for the empty answer, and the except block moves on to the next answer. The try block holds only the conversion, so other mistakes would still show up. The list stands in for typed answers so the example runs here; in a real program use `input()` inside `while True`.

## Example 2: Different failures, different handling

Each kind of failure gets its own message. "plums" converts fine to 0, so the division `0 / 0` raises a ZeroDivisionError. The ValueError message from `int()` is included to show exactly what could not be read.
