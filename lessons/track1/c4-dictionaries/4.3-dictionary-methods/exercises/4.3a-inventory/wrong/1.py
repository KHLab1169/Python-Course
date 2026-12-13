stock = {'apples': 10, 'bread': 4, 'milk': 6}
print('Start:', stock)
print('Apples in stock:', stock['apples'])
print('Bananas in stock:', stock['bananas'])
stock.update({'bread': 12, 'bananas': 20})
print('After delivery:', stock)
stock.pop('milk')
print('Now:', stock)
