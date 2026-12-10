class OutOfStock(Exception):
    """Raised when an order asks for more than is in stock."""

stock = {"tea": 3, "cake": 0}

def order(item, quantity):
    available = stock.get(item, 0)
    if quantity > available:
        raise OutOfStock(f"wanted {quantity} {item}, only {available} left")
    stock[item] = available - quantity
    return f"ordered {quantity} {item}"

print(OutOfStock.__mro__[1].__name__)   # its parent class
print(order("tea", 2))
print(order("cake", 1))                 # raises OutOfStock