# The letter has two placeholders: {name} and {item}
template = 'Dear {name}, your {item} has shipped. Thank you for your order!'

# Each customer is a dictionary with the same two keys
customer1 = {'name': 'Ana', 'item': 'blue kettle'}
customer2 = {'name': 'Ben', 'item': 'hiking boots'}
customer3 = {'name': 'Chen', 'item': 'Python book'}

# Fill the same template three times
print(template.format_map(customer1))
print(template.format_map(customer2))
print(template.format_map(customer3))