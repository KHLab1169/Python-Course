def total(*prices, tax=0.15, **extras):
    """Sum prices plus named extras, then apply tax."""
    subtotal = sum(prices)
    for name, amount in extras.items():
        subtotal += amount
    return round(subtotal * (1 + tax), 2)

print(total(10, 20))
print(total(10, 20, tax=0.05, shipping=7.5))
print(total(10, 20, 0.05))   # 0.05 is treated as another price

def min_max(values):
    """Return the smallest and largest value."""
    return min(values), max(values)

lo, hi = min_max([4, 9, 1])
print(lo, hi)
print(total.__doc__)