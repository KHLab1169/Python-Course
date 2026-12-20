# A validated order

Write a frozen dataclass Order with three fields, sku, quantity and unit_price, that refuses invalid data when it is created:

- sku is a string like ABC-1234: three capital letters, a hyphen, four digits, and nothing else.
- quantity is a whole number from 1 to 1000. True and False don't count as whole numbers.
- unit_price is a Decimal greater than 0, with at most two decimal places.

An invalid value raises ValueError with a message that starts with the field's name and a colon, such as "quantity: must be between 1 and 1000, got 0". Add a total property: quantity times unit_price.

## Hints

- @dataclass(frozen=True), the three fields with type hints, and a __post_init__ method that checks them in order.
- re.fullmatch(r"[A-Z]{3}-\d{4}", sku) matches the whole string. For the quantity, check isinstance(q, int) and not isinstance(q, bool), then the range.
- For the price: isinstance(price, Decimal), price > 0, and price.as_tuple().exponent >= -2 (the exponent is -2 for 2.50, -3 for 2.505).

## Explanation

Because __post_init__ runs as part of creating the object, there is no way to get hold of an invalid Order, and frozen=True means a valid one can't be changed into an invalid one. Code that receives an Order can rely on it without checking again. Starting every message with the field name makes the errors easy to show next to the right form field, or to test.
