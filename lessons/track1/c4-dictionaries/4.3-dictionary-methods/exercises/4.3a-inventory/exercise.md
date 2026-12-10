# Inventory

Keep a stock dictionary. Use get to read counts safely, update to add a delivery, and pop to remove a product, printing the result after each step.

## Hints

- Start with a dictionary such as {'apples': 10, 'bread': 4, 'milk': 6} and print it.
- stock.get('bananas', 0) returns 0 instead of crashing when bananas is missing. Put the delivery in its own dictionary and pass it to stock.update().
- stock.pop('milk') removes milk and returns how many there were, so you can print that number.

## Explanation

In the model answer the delivery has 12 bread, and bread goes from 4 to 12, not 16: update replaces values, it does not add them. To add a delivery to existing stock you would write stock['bread'] = stock.get('bread', 0) + 12. pop raises KeyError for a missing key unless you give it a default, as in stock.pop('milk', 0).
