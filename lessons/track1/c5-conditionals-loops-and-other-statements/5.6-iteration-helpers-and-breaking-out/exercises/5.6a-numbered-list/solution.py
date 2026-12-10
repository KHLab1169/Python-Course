shopping = ['eggs', 'milk', 'bread']
prices = [3.49, 2.99, 4.25]

# enumerate gives a counter and the item; start=1 makes it count from 1
for number, item in enumerate(shopping, start=1):
    print(f'{number}. {item}')

print()   # a blank line between the two lists

# zip walks through both lists at the same time
for item, price in zip(shopping, prices):
    print(f'{item:<8} ${price:.2f}')