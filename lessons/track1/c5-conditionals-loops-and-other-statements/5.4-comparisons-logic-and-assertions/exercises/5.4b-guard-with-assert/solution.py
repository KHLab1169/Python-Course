percent = float(input('Percentage: '))

# assert stops the program with AssertionError when the condition is false
assert 0 <= percent <= 100, 'percentage must be between 0 and 100'

print('You scored', percent, 'percent')

# Sample run with a bad value:
# Percentage: 150
# Traceback (most recent call last):
#   ...
# AssertionError: percentage must be between 0 and 100