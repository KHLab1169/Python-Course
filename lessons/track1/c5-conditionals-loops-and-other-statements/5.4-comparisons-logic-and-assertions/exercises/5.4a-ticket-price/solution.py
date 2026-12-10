age = int(input('Age: '))
price = 14

# One combined condition: under 12 OR 65 and over
if age < 12 or age >= 65:
    price = price / 2

print(f'Your ticket costs ${price:.2f}')

# Sample run:
# Age: 70
# Your ticket costs $7.00