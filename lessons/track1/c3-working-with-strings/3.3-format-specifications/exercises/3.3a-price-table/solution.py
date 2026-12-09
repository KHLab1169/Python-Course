# Header, using the same widths as the rows so the columns line up
print(f"{'Item':<12}{'Price':>8}")
print("-" * 20)

# Each row: name left-aligned in 12 characters, price right-aligned in 8 with 2 decimals
print(f"{'Bread':<12}{2.5:>8.2f}")
print(f"{'Cheese':<12}{11.99:>8.2f}")
print(f"{'Tea':<12}{4:>8.2f}")