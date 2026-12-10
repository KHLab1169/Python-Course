def show(*args, **kwargs):
    print('positional:', args)     # a tuple
    print('keyword:   ', kwargs)   # a dictionary

show(1, 2, colour='red')

def add(a, b, c):
    return a + b + c

numbers = [1, 2, 3]
print(add(*numbers))              # * spreads the list into three arguments
options = {'a': 10, 'b': 20, 'c': 30}
print(add(**options))             # ** spreads the dictionary into keyword arguments