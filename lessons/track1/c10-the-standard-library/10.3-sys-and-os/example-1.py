import sys

sys.argv = ["total.py", "4.50", "12", "3.25"]     # what typing `python total.py 4.50 12 3.25` gives

script, *numbers = sys.argv
print("script:", script)
print("arguments:", numbers, "(strings)")
total = sum(float(n) for n in numbers)
print(f"total: {total:.2f}")

if not numbers:
    sys.exit("usage: python total.py NUMBER [NUMBER ...]")
print("Python 3.8 or newer:", sys.version_info >= (3, 8))