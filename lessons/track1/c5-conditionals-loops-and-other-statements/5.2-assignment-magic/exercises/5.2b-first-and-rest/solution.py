scores = [72, 88, 95, 61, 79]

# The starred name collects everything the other names do not claim
first, *middle, last = scores
print('first: ', first)
print('middle:', middle)    # always a list, even when it is empty
print('last:  ', last)