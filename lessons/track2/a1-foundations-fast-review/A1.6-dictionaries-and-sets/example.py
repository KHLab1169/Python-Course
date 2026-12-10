stock = {"apples": 3, "pears": 0}
print(stock.get("plums", 0))
stock["plums"] = stock.get("plums", 0) + 5

by_letter = {}
for fruit in stock:
    by_letter.setdefault(fruit[0], []).append(fruit)
print(stock)
print(by_letter)

for name, qty in stock.items():
    if qty == 0:
        print("out of", name)

python_devs = {"ada", "guido", "grace"}
rust_devs = {"grace", "linus"}
print(sorted(python_devs & rust_devs), sorted(python_devs | rust_devs))
print(sorted(python_devs - rust_devs), sorted(python_devs ^ rust_devs))