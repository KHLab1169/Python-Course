import numpy as np

# daily highs in °C for one week: rows are cities, columns are days
highs = np.array([
    [-3.0, -1.5, 0.5, 2.0, -4.5, -6.0, -2.0],    # Montréal
    [4.5, 6.0, 5.5, 7.0, 8.5, 6.5, 5.0],         # Paris
    [18.0, 21.5, 23.0, 22.0, 19.5, 17.0, 20.0],  # Lisbon
])
cities = np.array(["Montréal", "Paris", "Lisbon"])

print(highs.shape, highs.dtype)
print("weekly mean:", highs.mean(axis=1).round(1))          # axis=1: across columns
print("in °F, Montréal:", (highs[0] * 9 / 5 + 32).round())  # math on every element
print("days below zero:", (highs < 0).sum(axis=1))           # True counts as 1
print("warmest city each day:", cities[highs.argmax(axis=0)])
print("day-to-day change, Paris:", np.diff(highs[1]))
