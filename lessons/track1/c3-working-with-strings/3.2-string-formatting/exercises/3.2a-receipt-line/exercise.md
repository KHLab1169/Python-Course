# Receipt line

Given item = 'Coffee', qty = 2, price = 3.5, print 'Coffee x2 = $7.00' three ways: f-string, format(), and %.

## Hints

- The total is qty * price, and :.2f shows two decimals.
- In an f-string, write the expressions inside {}: {item}, {qty} and {qty * price:.2f}.
- With %, use %s for text, %d for a whole number and %.2f for a price, and put the values in a tuple after the %.

## Explanation

Each style fills slots in a template with values. The .2f part means a float with two decimals, so 7.0 shows as 7.00. With the % style the values must be in a tuple when there is more than one; forgetting the brackets is a common error.
