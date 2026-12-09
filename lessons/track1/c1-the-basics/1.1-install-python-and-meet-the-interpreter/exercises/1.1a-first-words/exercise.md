# First words

In the editor, print your name, then print the sum of 2025 and 17. Then make a typo on purpose (prnt), click Run and read the error message: which line, which name? Remove the typo (or put # in front of it) before you submit, because an error stops the graded program.

## Hints

- Text goes inside quotes inside print(), for example print("...").
- For the sum, put the expression inside print(): print(2025 + 17). In a program, a value on its own line is worked out but never shown.
- Type prnt("hi") and look at the last line of the message: it names the kind of error and the name Python did not recognise.

## Explanation

The last line of an error message is the most useful part: NameError means Python met a name it does not know, here prnt. Since Python 3.10 it even suggests the name you probably meant. A common beginner mistake is to stop reading at the word Traceback; read down to the last line instead.
