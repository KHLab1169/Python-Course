def add_item(items, item):
    items.append(item)
    return items


original = ['tea', 'sugar']
updated = add_item(original, 'lemon')
print('original:', original)
print('updated: ', updated)
