def countdown(n):
    if n == 0:                 # base case: stop here
        print('Liftoff!')
    else:
        print(n)
        countdown(n - 1)       # call itself with a smaller problem

def power(x, n):
    """Return x to the power n, for whole numbers n >= 0."""
    if n == 0:
        return 1
    return x * power(x, n - 1)

countdown(3)
print(power(2, 10))
print(list(map(str.upper, ['a', 'b'])))
print(list(filter(lambda n: n > 2, [1, 2, 3, 4])))