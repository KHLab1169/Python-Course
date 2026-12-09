# while repeats as long as its condition is true
count = 3
while count > 0:
    print('count is', count)
    count -= 1

# for goes through the items of a sequence one by one
for fruit in ['apple', 'pear']:
    print('I like', fruit)

# range(1, 4) gives 1, 2, 3 (the end is not included)
for n in range(1, 4):
    print(n, 'squared is', n * n)

# Looping over items() gives (key, value) pairs
ages = {'Ana': 34, 'Ben': 28}
for name, age in ages.items():
    print(name, 'is', age)