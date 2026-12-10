names = ['Ana', 'Ben', 'Cleo']
ages = [34, 28, 41]

for name, age in zip(names, ages):         # pairs the items up
    print(name, age)

for i, name in enumerate(names, start=1):  # counts as it goes
    print(i, name)

print(sorted(ages), list(reversed(names)))

for n in range(10):
    if n % 2 == 0:
        continue        # skip even numbers and go on to the next one
    if n > 7:
        break           # leave the loop completely
    print('odd:', n)