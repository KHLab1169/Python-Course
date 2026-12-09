from functools import partial, reduce
from operator import mul

prices = [12.5, 3.0, 40.0, 7.25]

with_tax = list(map(lambda p: round(p * 1.15, 2), prices))
cheap = list(filter(lambda p: p < 10, prices))
product = reduce(mul, [1, 2, 3, 4])

# partial fixes some arguments now and leaves the rest for later.
to_binary = partial(int, base=2)

print(with_tax)
print(cheap)
print(product)
print(to_binary("1011"))

# A key function is a small function too.
words = ["kiwi", "Banana", "apple"]
print(sorted(words, key=str.lower))
