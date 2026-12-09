# Converter window

A window that converts Celsius to Fahrenheit when the user types a number and presses a button.

## Hints

- Write the conversion as a normal function first, for example convert(text), that returns the answer as a string. Test it without any window.
- In the window you need an Entry for the input, a Button, and a Label for the result. The button's function reads the entry, calls convert and puts the answer in the label.
- float() raises ValueError for text like "abc". Catch it and return a helpful message instead of crashing.

## Explanation

Keeping the arithmetic in convert() means you can test it with plain asserts, while the window code only moves text around. This split between logic and interface is a habit worth keeping in every GUI program. Without the try block, typing a letter would print an error in the terminal and the label would never change.
