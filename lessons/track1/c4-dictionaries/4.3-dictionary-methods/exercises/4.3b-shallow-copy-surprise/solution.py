import copy   # the copy module provides deepcopy

original = {'name': 'Team A', 'members': ['Ana', 'Ben']}

# copy() makes a new dictionary, but the list inside is shared
shallow = original.copy()
shallow['members'].append('Cleo')   # changes the one shared list
shallow['name'] = 'Team B'          # replacing a value only affects the copy
print('original:', original)        # Cleo appears here too!
print('shallow: ', shallow)

# deepcopy copies the list as well, so the two are fully separate
deep = copy.deepcopy(original)
deep['members'].append('Dev')
print('original:', original)        # no Dev here
print('deep:    ', deep)