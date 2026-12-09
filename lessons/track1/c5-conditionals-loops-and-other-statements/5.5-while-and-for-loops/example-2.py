for letter in "abc":
    print(letter.upper(), end=" ")
print()

for n in range(10, 0, -3):
    print(n, end=" ")
print()

prices = {"tea": 2.5, "cake": 3.75, "soup": 5.0}
total = 0
for item, price in prices.items():
    total += price
    print(f"{item:<5} {price:>5.2f}")
print(f"{'total':<5} {total:>5.2f}")