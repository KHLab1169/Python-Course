def reassign(number, items):
    number = number + 10      # the local name now refers to a new number
    items = items + ["new"]   # + builds a new list; only the local name moves

def mutate(items):
    items.append("added")     # changes the one list both names refer to

n = 5
shopping = ["milk"]
reassign(n, shopping)
print(n, shopping)

mutate(shopping)
print(shopping)