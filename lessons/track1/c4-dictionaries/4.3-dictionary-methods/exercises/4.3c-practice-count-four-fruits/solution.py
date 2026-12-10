counts = {}

fruit = input("Fruit: ")
counts[fruit] = counts.get(fruit, 0) + 1
fruit = input("Fruit: ")
counts[fruit] = counts.get(fruit, 0) + 1
fruit = input("Fruit: ")
counts[fruit] = counts.get(fruit, 0) + 1
fruit = input("Fruit: ")
counts[fruit] = counts.get(fruit, 0) + 1

print(counts)
# Chapter 5 shows how a loop repeats those two lines for you.
