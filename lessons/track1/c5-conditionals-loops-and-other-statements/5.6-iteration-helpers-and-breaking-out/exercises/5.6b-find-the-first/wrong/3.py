numbers = [12, 19, 33, 49, 50, 63]
for n in numbers:
    if n % 7 == 0:
        print('First number divisible by 7:', n)
        break
    else:
        print('No number is divisible by 7')
