a = 'left'
b = 'right'
print('before:', a, b)

# The right side builds the pair (b, a) first, then unpacks it into a and b
a, b = b, a
print('after: ', a, b)