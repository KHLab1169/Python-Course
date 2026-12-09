template = "{name:<8} owes ${amount:>7.2f}  (due {due})"

ada = {"name": "Ada", "amount": 120.5, "due": "Dec 1"}
ben = {"name": "Ben", "amount": 9.99, "due": "Nov 25", "note": "paid half"}
cy = {"name": "Cy", "amount": 1500, "due": "Jan 10"}

print(template.format_map(ada))
print(template.format_map(ben))
print(template.format_map(cy))