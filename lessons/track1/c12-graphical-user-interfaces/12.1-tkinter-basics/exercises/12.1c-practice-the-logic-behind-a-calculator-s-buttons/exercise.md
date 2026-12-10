# Practice: The logic behind a calculator's buttons

A GUI program is easiest to test when the widgets only pass clicks to plain functions. Write the function a calculator's buttons would call.

Specification: press(display, key) takes the text currently shown and the key pressed, and returns the new text.
- A digit "0" to "9" is added at the end, except that a display of exactly "0" is replaced by the digit.
- "." adds a decimal point, but only if the display has none yet.
- "C" clears the display to "0".
- "<" removes the last character; removing the only character gives "0".
- Any other key leaves the display unchanged.

Examples:
- press("0", "7") returns "7"
- press("12", "3") returns "123"
- press("1.5", ".") returns "1.5"
- press("8", "<") returns "0"

## Hints

- Handle the special keys first, each with its own if and return.
- display[:-1] removes the last character; `or "0"` turns an empty result into "0".
- Check a digit with key in "0123456789" and len(key) == 1, because "" and "12" are also "in" that string.

## Explanation

With the logic in press(), each button's command is one line, such as command=lambda: show(press(shown.get(), "7")), and every rule can be tested without opening a window. The len(key) == 1 check matters because the in operator on strings looks for substrings: "" and "12" are both in "0123456789".
