original = {'name': 'Team A', 'members': ['Ana', 'Ben']}
shallow = original.copy()
shallow['members'].append('Cleo')
print('original:', original)
print('shallow: ', shallow)
deep = original.copy()
deep['members'].append('Dev')
print('original:', original)
print('deep:    ', deep)
