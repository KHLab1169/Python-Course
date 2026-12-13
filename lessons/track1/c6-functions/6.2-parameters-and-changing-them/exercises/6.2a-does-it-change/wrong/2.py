x = 10
stuff = ['a', 'b']


def add_one():
    global x
    x = x + 1


def add_to_list():
    stuff.append('surprise')


add_one()
add_to_list()
print('outside:', x, stuff)
