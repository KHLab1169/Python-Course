def hello(name, greeting='Hello', punctuation='!'):
    return f'{greeting}, {name}!'


print(hello('Ana'))
print(hello('Ben', 'Good morning'))
print(hello('Cleo', punctuation='?'))
print(hello(punctuation='!!!', greeting='Hey', name='Dev'))
