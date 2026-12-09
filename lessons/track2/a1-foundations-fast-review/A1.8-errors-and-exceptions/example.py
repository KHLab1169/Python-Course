class OutOfStock(Exception):
    """Raised when an order asks for more than we have."""

stock = {"lamp": 2}

def order(item, qty):
    if item not in stock:
        raise KeyError(item)
    if qty > stock[item]:
        raise OutOfStock(f"only {stock[item]} {item} left")
    stock[item] -= qty
    return stock[item]

for item, qty in [("lamp", 1), ("lamp", 5), ("desk", 1)]:
    try:
        left = order(item, qty)
    except OutOfStock as err:
        print("Sorry:", err)
    except KeyError as err:
        print("Unknown item:", err)
    else:
        print(f"Ordered {qty} {item}, {left} left")
    finally:
        print("  checked", item)