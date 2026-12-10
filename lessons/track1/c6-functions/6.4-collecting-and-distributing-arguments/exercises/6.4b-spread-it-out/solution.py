words = ['red', 'green', 'blue']
settings = {'sep': ' | ', 'end': ' <-- done\n'}

print(*words)                  # same as print('red', 'green', 'blue')
print(*words, **settings)      # also passes sep=' | ' and end=' <-- done\n'