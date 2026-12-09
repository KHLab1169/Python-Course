item = "Coffee"
qty = 2
price = 3.5

# 1. f-string: expressions go straight into the {}
print(f"{item} x{qty} = ${qty * price:.2f}")

# 2. format(): the {} slots are filled in order
print("{} x{} = ${:.2f}".format(item, qty, qty * price))

# 3. % formatting: %s text, %d whole number, %.2f two decimals
print("%s x%d = $%.2f" % (item, qty, qty * price))