menu = {"tea": 2.5, "coffee": 3.0, "cake": 4.0}
item = input().strip().lower()
qty = int(input())
order = {"qty": qty, "item": item, "total": qty * menu[item]}
print("{qty} x {item} = {total:.2f}".format_map(order))
