template = 'Dear {name}, your {item} has shipped. Thank you for your order!'
customer1 = {'name': 'Ana', 'item': 'blue kettle'}
customer2 = {'name': 'Ben', 'item': 'hiking boots'}
customer3 = {'name': 'Chen', 'item': 'Python book'}
print(template.format_map(customer1))
print(template.format_map(customer1))
print(template.format_map(customer1))
