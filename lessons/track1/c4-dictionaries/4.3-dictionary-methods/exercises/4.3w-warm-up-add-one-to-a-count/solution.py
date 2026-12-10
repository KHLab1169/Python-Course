stock = {"apple": 3, "pear": 0}
fruit = input("Fruit: ")
stock[fruit] = stock.get(fruit, 0) + 1
print(stock[fruit])
