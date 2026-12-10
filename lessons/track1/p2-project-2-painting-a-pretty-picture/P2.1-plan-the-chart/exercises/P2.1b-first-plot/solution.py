import matplotlib
matplotlib.use("Agg")                # draw to files only, no window needed
import matplotlib.pyplot as plt

days = [1, 2, 3, 4, 5, 6, 7]
minutes_studied = [20, 35, 0, 45, 30, 60, 50]

plt.plot(days, minutes_studied)
plt.savefig("chart.png")
print("Saved chart.png")
