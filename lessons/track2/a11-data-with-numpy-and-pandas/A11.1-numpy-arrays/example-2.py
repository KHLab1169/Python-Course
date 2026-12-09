import time
import numpy as np

highs = np.array([[-3.0, -1.5, 0.5], [1.0, 2.5, 3.0]])
city_mean = highs.mean(axis=1, keepdims=True)          # shape (2, 1)
print(city_mean.shape, "->", (highs - city_mean).round(2).tolist())

week = np.arange(10)
first_half = week[:5]
first_half[0] = 99
print("slice is a view:", week[:3], "| copy is independent:", week[5:].copy().base is None)

values = np.random.default_rng(0).random(1_000_000)
start = time.perf_counter()
total_loop = sum(v * v for v in values.tolist())
t_loop = time.perf_counter() - start
start = time.perf_counter()
total_np = float((values * values).sum())
t_np = time.perf_counter() - start
print("same result:", np.isclose(total_loop, total_np), "| NumPy over 10x faster:", t_loop > 10 * t_np)