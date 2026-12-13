def add_item(items, item):
    return items.append(item)


original = ['tea', 'sugar']
updated = add_item(original, 'lemon')
print('original:', original)
print('updated: ', updated)
