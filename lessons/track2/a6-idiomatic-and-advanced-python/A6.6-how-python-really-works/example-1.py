def add_item(basket, item):
    basket.append(item)          # mutates the caller's list

def replace_basket(basket):
    basket = ["new"]             # rebinds the local name only
    return basket

mine = ["tea"]
add_item(mine, "cake")
replace_basket(mine)
print(mine)

a = (1, 2)
b = a
a += (3,)                        # tuples are immutable: a new tuple, a rebound name
print(a, b, a is b)

x = [1, 2]
y = x
x += [3]                         # lists are mutable: += extends in place
print(x, y, x is y)
print([1, 2] == [1, 2], [1, 2] is [1, 2], None is None)