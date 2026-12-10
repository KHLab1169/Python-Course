number = 1234567.891

print(f"{number:,}")                    # thousands separators
print(f"{number / 10_000_000:.2%}")     # as a percentage of 10,000,000
print(f"{number:e}")                    # scientific notation
print(f"{number:015.3f}")               # zero-padded to 15 characters, 3 decimals