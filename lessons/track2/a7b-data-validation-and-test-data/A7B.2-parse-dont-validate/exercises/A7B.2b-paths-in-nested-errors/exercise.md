# Paths in nested errors

An order arrives as JSON: {"customer": "ana", "items": [{"sku": "A-1", "quantity": 2}, ...]}. The starter has the dataclasses Item(sku, quantity) and Order(customer, items), and a ParseError exception with an errors list.

Write parse_order(raw), returning an Order whose items is a tuple of Item objects, or raising ParseError with every problem. Each message starts with the path to the bad value:

- "customer: must be a non-empty string"
- "items: must be a non-empty list"
- "items[2]: must be an object", if an item isn't a dictionary
- "items[2].sku: must be a non-empty string"
- "items[2].quantity: must be a whole number of at least 1" (True and False don't count)

Check the customer first, then the items in order, sku before quantity.

## Hints

- Write parse_item(raw, path, errors): it appends messages that start with path and returns an Item, or None if there was a problem.
- In parse_order, loop with enumerate and pass f"items[{index}]" as the path, sharing one errors list.
- After the loop, raise ParseError(errors) if the list isn't empty; otherwise return Order(customer, tuple(items)).

## Explanation

Passing the path down is what makes nested errors usable: the item parser doesn't know where it sits in the document, so the caller tells it. Sharing one list of errors collects problems from every level in a single pass, in the order they appear in the input. Pydantic and JSON Schema validators report errors exactly this way, as a path plus a message.
