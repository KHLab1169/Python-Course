def try_to_change(number, items):
    number = number + 10        # points the local name at a new number
    items.append('extra')       # changes the list object itself

n = 5
shopping = ['milk']
try_to_change(n, shopping)
print(n)          # still 5
print(shopping)   # the list did change