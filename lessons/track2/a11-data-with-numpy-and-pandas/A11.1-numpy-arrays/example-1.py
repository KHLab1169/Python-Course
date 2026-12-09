import numpy as np

cities = ["Montréal", "Toronto", "Vancouver"]
highs = np.array([
    [-3.0, -1.5, 0.5, 2.0, -4.0, -6.5, -2.0],
    [1.0, 2.5, 3.0, 4.5, 0.0, -1.0, 2.0],
    [7.5, 2.0, 6.5, 3.0, 8.5, 7.0, 1.0],
])
print(highs.shape, highs.dtype)
print("weekly mean per city:", {c: float(m) for c, m in zip(cities, highs.mean(axis=1).round(2))})
print("warmest city each day:", [cities[i] for i in highs.argmax(axis=0)])
print("days above zero per city:", (highs > 0).sum(axis=1))
print("Montréal's freezing days:", highs[0][highs[0] < 0])
print("in Fahrenheit:", (highs[1] * 9 / 5 + 32).round(1))
print("labels:", np.where(highs[2] >= 8, "mild", "cool"))