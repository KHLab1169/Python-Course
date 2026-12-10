# Compound interest in the REPL

Use the REPL to find the balance of 1,000 at 5% compounded monthly for 10 years. Then wrap it in a script taking principal, rate and years.

## Hints

- Monthly compounding means 12 periods a year, each earning the annual rate divided by 12.
- The formula is principal * (1 + rate / 12) ** (12 * years), with the rate as a decimal (5% is 0.05).
- In the script, read the three values from sys.argv and convert them with float() before doing arithmetic.

## Explanation

The REPL is ideal for trying the formula once; the script turns it into something reusable. Arguments from sys.argv are strings, so float() is required before arithmetic. A common mistake is using 5 instead of 0.05 for the rate, which produces an enormous balance.
