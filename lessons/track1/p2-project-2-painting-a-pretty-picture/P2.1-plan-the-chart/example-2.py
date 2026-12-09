import matplotlib
matplotlib.use("Agg")                     # draw to files, no window needed
import matplotlib.pyplot as plt
from pathlib import Path

days = ["Mon", "Tue", "Wed", "Thu", "Fri"]
steps = [6200, 8450, 4100, 9900, 7300]

plt.bar(days, steps)
plt.title("Steps this week")
plt.savefig("steps.png")
print("saved", Path("steps.png").stat().st_size > 1000, "| image format:", Path("steps.png").read_bytes()[1:4].decode())