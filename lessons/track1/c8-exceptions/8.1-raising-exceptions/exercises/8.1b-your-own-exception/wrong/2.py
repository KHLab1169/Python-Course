class OutOfStock(Exception):
    """Raised when someone tries to buy an item we have run out of."""


stock = {"apple": 3, "pear": 0}


def buy(item):
    if stock[item] == 0:
        print(f"Sorry, we are out of {item}s")
        return None
    stock[item] -= 1
    return f"You bought one {item}. {stock[item]} left."


print(buy("apple"))
