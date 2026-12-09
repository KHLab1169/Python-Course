# Safe division

Ask for two numbers and divide them. Catch ZeroDivisionError and ValueError with different messages.

## Hints

- Put both input() calls, the conversions and the division inside one try block.
- Add except ValueError: for text that is not a number and except ZeroDivisionError: for a zero divisor.
- Use float(input(...)) so 3.5 works too, and give each except its own friendly message.

## Explanation

float() raises ValueError for text it cannot read, and / raises ZeroDivisionError for a zero divisor. Separate except clauses let you explain each problem properly. A common mistake is a bare except: that catches everything, including typos in your own code, and hides real bugs behind a misleading message.
