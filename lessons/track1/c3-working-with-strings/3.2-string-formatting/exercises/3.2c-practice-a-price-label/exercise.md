# Practice: A price label

Write a program that reads an item name and a price, then prints a label with an f-string.

Input: two lines, the item and the price (which may have decimals).

Output: one line in exactly this form: tea: $2.50

Examples:
- tea and 2.5 print tea: $2.50
- notebook and 12 print notebook: $12.00

Edge cases: the price always has two decimals: 3.999 prints $4.00.

## Hints

- Convert the price with float().
- Inside an f-string, {price:.2f} shows exactly two decimals.
- The $ before the brace is plain text.

## Explanation

:.2f always shows two decimals and rounds, which round(price, 2) cannot do on its own (it gives 2.5, not 2.50). Format specs are the right tool for money.
