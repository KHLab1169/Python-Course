percent = float(input('Percentage: '))
assert percent < 0 or percent > 100, 'percentage must be between 0 and 100'
print('You scored', percent, 'percent')
