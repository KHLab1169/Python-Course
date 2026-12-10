stock = {'apples': 10, 'bread': 4, 'milk': 6}
print('Start:', stock)

# get returns a default instead of crashing when the key is missing
print('Apples in stock:', stock.get('apples', 0))
print('Bananas in stock:', stock.get('bananas', 0))

# update adds new keys and REPLACES the values of existing ones
delivery = {'bread': 12, 'bananas': 20}
stock.update(delivery)
print('After delivery:', stock)

# pop removes a key and gives back its value
removed = stock.pop('milk')
print('Stopped selling milk; there were', removed, 'left')
print('Now:', stock)