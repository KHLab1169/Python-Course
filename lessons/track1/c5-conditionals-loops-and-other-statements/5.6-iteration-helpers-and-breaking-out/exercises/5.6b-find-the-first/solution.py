numbers = [12, 19, 33, 49, 50, 63]

for n in numbers:
    if n % 7 == 0:
        print('First number divisible by 7:', n)
        break                     # stop looking once we found one
else:
    # runs only when the loop finished without hitting break
    print('No number is divisible by 7')

# Try numbers = [1, 2, 3] to see the else branch.