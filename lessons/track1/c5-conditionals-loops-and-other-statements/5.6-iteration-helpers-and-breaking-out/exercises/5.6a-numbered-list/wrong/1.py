shopping = ['eggs', 'milk', 'bread']
prices = [3.49, 2.99, 4.25]
for number, item in enumerate(shopping):
    print(f'{number}. {item}')
print()
for item, price in zip(shopping, prices):
    print(f'{item:<8} ${price:.2f}')
