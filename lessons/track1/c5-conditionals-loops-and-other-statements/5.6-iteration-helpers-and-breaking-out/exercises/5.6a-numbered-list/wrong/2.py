shopping = ['eggs', 'milk', 'bread']
prices = [3.49, 2.99, 4.25]
for number, item in enumerate(shopping, start=1):
    print(f'{number}. {item}')
print()
for item in shopping:
    print(item)
for price in prices:
    print(f'${price:.2f}')
