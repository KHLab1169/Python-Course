import statistics as stats
from math import sqrt as square_root

marks = [72, 88, 95, 61, 79]
print("mean:", stats.mean(marks))
print("median:", stats.median(marks))
print("spread:", round(stats.stdev(marks), 1))
print("side of a 50 m² square:", round(square_root(50), 2), "m")