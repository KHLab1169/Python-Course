def describe_pet(name, kind='dog', age=1):
    return f'{name} is a {age}-year-old {kind}.'

print(describe_pet('Rex'))
print(describe_pet('Tom', 'cat'))
print(describe_pet('Polly', kind='parrot', age=12))
print(describe_pet(age=3, name='Bo'))