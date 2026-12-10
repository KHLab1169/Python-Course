temperature = 18

if temperature > 25:
    print('Shorts weather')
elif temperature > 15:
    print('A light jacket will do')
else:
    print('Bring a coat')

# Empty strings, 0, empty lists and None count as false
name = ''
if not name:
    print('No name given')

# The conditional expression picks one of two values
status = 'warm' if temperature > 20 else 'cool'
print('It is', status)