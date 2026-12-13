def flatten(nested):
    for item in nested:
        if isinstance(item, list):
            for sub in item:
                yield sub
        else:
            yield item


print(list(flatten([1, [2, [3, 4]], 5])))
