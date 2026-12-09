# Interpreter as a calculator

Work out how many minutes are in a week and how many seconds are in a 365-day year: print each calculation, letting Python do the arithmetic.

## Hints

- Break it into pieces: seconds in a minute, minutes in an hour, hours in a day, days in a week.
- Multiplication uses the * symbol, and you can chain several of them in one line.
- Minutes in a week is 60 * 24 * 7. For seconds in a year, start with 60 * 60 and keep multiplying.

## Explanation

print() shows the result of each expression, so you never need a calculator while you have Python open. Writing the calculation as separate factors (60 * 60 * 24 * 365) also documents how you got the number, which is easier to check than 31536000 typed by hand.
