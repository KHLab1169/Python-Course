age = int(input('Age: '))
price = 14
if age < 12 and age >= 65:
    price = price / 2
print(f'Your ticket costs ${price:.2f}')
