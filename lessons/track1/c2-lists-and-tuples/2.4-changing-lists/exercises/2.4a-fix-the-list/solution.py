fruits = ["apple", "banana", "cherry", "date"]

fruits[1] = "blueberry"     # replace the item at position 1
print(fruits)

del fruits[-1]              # remove the last item
print(fruits)

fruits[0:0] = ["apricot"]   # insert at the front with an empty slice
print(fruits)