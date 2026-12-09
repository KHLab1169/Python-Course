def add_bad(item, bag=[]):
    bag.append(item)
    return bag

def add_good(item, bag=None):
    if bag is None:
        bag = []
    bag.append(item)
    return bag

print(add_bad("tea"), add_bad("cake"))
print(add_good("tea"), add_good("cake"))
print(add_bad.__defaults__, "- the default list was created once and kept")