def add_one(number):
    number = number + 1           # makes the local name point to a new number
    print('inside add_one:', number)

def add_to_list(items):
    items.append('surprise')      # changes the list the caller passed in
    print('inside add_to_list:', items)

x = 10
add_one(x)
print('outside, x is still', x)

stuff = ['a', 'b']
add_to_list(stuff)
print('outside, stuff is now', stuff)