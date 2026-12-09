def flatten(nested):
    for item in nested:
        if isinstance(item, list):
            yield from flatten(item)     # hand on everything the inner call yields
        else:
            yield item

print(list(flatten([1, [2, [3, 4]], [], [[5]], 6])))

def ids(prefix):
    number = 1
    while True:                          # safe: runs only when asked
        yield f"{prefix}-{number:04}"
        number += 1

order_ids = ids("ORD")
print([next(order_ids) for _ in range(3)])
print(next(order_ids))