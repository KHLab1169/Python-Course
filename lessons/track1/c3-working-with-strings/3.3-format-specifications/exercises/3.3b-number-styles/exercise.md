# Number styles

Print 1234567.891 with a thousands separator, as a percentage of 10,000,000, in scientific notation, and padded with zeros to 15 characters.

## Hints

- A comma after the colon adds thousands separators: {n:,}.
- For the percentage, divide by 10,000,000 first and use the % format type.
- e gives scientific notation, and 015 pads with zeros to 15 characters (add .3f to keep three decimals).

## Explanation

The % format type multiplies by 100 and adds the percent sign for you, so you divide but do not multiply. In 015.3f the 0 means pad with zeros, 15 is the total width including the decimal point, and .3f keeps three decimals. Underscores in 10_000_000 are just there to make the number easier to read.
