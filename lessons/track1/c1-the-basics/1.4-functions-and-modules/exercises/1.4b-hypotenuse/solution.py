import math

a = float(input("First short side: "))
b = float(input("Second short side: "))

# Pythagoras: the long side is the square root of a squared plus b squared
c = math.sqrt(a ** 2 + b ** 2)
print("Longest side:", c)

# math.hypot does the same calculation in one call
print("Using math.hypot:", math.hypot(a, b))

# Sample run:
# First short side: 3
# Second short side: 4
# Longest side: 5.0
# Using math.hypot: 5.0