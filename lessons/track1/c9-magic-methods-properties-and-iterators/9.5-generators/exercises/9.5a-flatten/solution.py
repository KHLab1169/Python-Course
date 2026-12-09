def flatten(nested):
    for item in nested:
        if isinstance(item, list):
            for sub in flatten(item):    # flatten the inner list too
                yield sub                # (yield from flatten(item) is shorthand)
        else:
            yield item


print(list(flatten([1, [2, [3, 4]], 5])))     # [1, 2, 3, 4, 5]
print(list(flatten([[["deep"]], [], "text"])))