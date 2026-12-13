import copy
original = {'name': 'Team A', 'members': ['Ana', 'Ben']}
shallow = copy.deepcopy(original)
shallow['members'].append('Cleo')
print('original:', original)
print('shallow: ', shallow)
deep = copy.deepcopy(original)
deep['members'].append('Dev')
print('original:', original)
print('deep:    ', deep)
