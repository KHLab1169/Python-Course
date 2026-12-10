# Practice: Formatting money with defaults

Write money(amount, currency="$", decimals=2, suffix="") that formats an amount as text.

Specification:
- The result is the currency symbol, the amount with thousands separators and exactly decimals decimal places, then the suffix.
- If suffix is not empty, put one space before it.

Examples:
- money(1234.5) returns "$1,234.50"
- money(12, currency="€", decimals=0) returns "€12"
- money(15, suffix="per month") returns "$15.00 per month"

Edge cases: money(0) returns "$0.00"; keyword arguments may come in any order.

## Hints

- Give each optional parameter its default in the def line.
- A format spec can contain a nested field: {amount:,.{decimals}f}.
- Only add the space and suffix when suffix is not empty.

## Explanation

Defaults make the common call short, and keyword arguments let callers change just one option in any order. Nested fields in format specs let the number of decimals come from a variable.
