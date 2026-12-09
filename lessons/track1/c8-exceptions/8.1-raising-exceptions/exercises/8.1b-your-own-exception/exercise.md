# Your own exception

Create an OutOfStock exception and raise it from buy(item) when the item's count is zero.

## Hints

- class OutOfStock(Exception): with a docstring is a complete exception class.
- Inside buy, check whether stock[item] is 0 before doing anything else.
- raise OutOfStock(f"...{item}...") when the count is zero; otherwise subtract one and return a message.

## Explanation

A custom exception gives a problem its own name, so code that calls buy can catch exactly this situation and nothing else. Inheriting from Exception is all it needs. A common mistake is inheriting from BaseException instead; that family is reserved for things like pressing Ctrl+C and is skipped by ordinary except Exception handlers.
