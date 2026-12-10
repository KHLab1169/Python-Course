stock = {"apple": 3, "pear": 0}
fruit = input()
stock[fruit] = stock.get(fruit, 1) + 1
print(stock[fruit])
