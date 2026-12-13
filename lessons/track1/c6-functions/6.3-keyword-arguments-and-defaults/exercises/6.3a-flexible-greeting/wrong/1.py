def hello(name, greeting, punctuation):
    return f'{greeting}, {name}{punctuation}'


print(hello('Ana', 'Hello', '!'))
print(hello('Ben', 'Good morning', '!'))
print(hello('Cleo', 'Hello', '?'))
print(hello(punctuation='!!!', greeting='Hey', name='Dev'))
