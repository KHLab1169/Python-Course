def hello(name, greeting='Hello', punctuation='!'):
    return f'{greeting}, {name}{punctuation}'

print(hello('Ana'))                                      # all defaults
print(hello('Ben', 'Good morning'))                      # second argument by position
print(hello('Cleo', punctuation='?'))                    # skip greeting by naming punctuation
print(hello(punctuation='!!!', greeting='Hey', name='Dev'))   # all by name, any order