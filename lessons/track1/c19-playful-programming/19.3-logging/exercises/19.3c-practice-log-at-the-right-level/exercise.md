# Practice: Log at the right level

Replace print with logging in an order-processing function, using the level that fits each event.

Specification: process(orders, log) takes a list of (item, quantity, price_cents) tuples and a logging.Logger, and returns the total in cents of the valid orders.
- For each valid order (quantity at least 1), log at INFO: "ITEM x QUANTITY = TOTAL" with the line total in cents.
- A quantity of 0 is skipped with a WARNING: "ITEM: quantity 0, skipped".
- A negative quantity is skipped with an ERROR: "ITEM: negative quantity Q".
- At the end, log at DEBUG: "processed N orders, total T" where N counts every order seen.
- Use the logger you are given; print nothing.

Example: process([("tea", 2, 350), ("cake", 0, 400)], log) returns 700 and logs INFO "tea x 2 = 700", WARNING "cake: quantity 0, skipped" and DEBUG "processed 2 orders, total 700".

## Hints

- log.info, log.warning, log.error and log.debug each log at their level.
- Pass values as arguments rather than building the text yourself: log.info("%s x %d = %d", item, quantity, line).
- Check quantity == 0 before quantity < 0, and log the summary after the loop with len(orders).

## Explanation

Levels let the person running the program choose how much to see: a production server might show WARNING and above, while you debug with DEBUG on, without touching the code. Passing the values as arguments (lazy formatting) means the message is only built if that level is enabled, and log tools can group identical messages. The function takes the logger as a parameter, which is what made it testable here: the test hands in a logger with a handler that keeps every record.
