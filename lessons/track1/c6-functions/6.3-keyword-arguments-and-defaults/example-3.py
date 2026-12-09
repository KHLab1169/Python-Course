def add_bad(item, basket=[]):
    basket.append(item)
    return basket

def add_good(item, basket=None):
    if basket is None:
        basket = []
    basket.append(item)
    return basket

print(add_bad("a"), add_bad("b"))
print(add_good("a"), add_good("b"))