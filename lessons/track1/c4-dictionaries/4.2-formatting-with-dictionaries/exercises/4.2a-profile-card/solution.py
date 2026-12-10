# One person's details, stored under descriptive keys
person = {'name': 'Maya', 'city': 'Montreal', 'age': 29}

# A template whose placeholders are named after the keys.
# :<15 pads each value to 15 characters so the box lines up.
card = """+-----------------------+
| Name: {name:<15} |
| City: {city:<15} |
| Age:  {age:<15} |
+-----------------------+"""

# format_map fills every {key} with person[key]
print(card.format_map(person))