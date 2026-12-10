def add_item(items, item):
    """Return a new list with item added; the original list is not changed."""
    return items + [item]         # + builds a brand new list

original = ['tea', 'sugar']
updated = add_item(original, 'lemon')
print('original:', original)
print('updated: ', updated)