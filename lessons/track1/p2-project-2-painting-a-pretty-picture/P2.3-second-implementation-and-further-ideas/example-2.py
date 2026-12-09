import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

months = ["Jun", "Jul", "Aug", "Sep", "Oct", "Nov"]
rain = [82, 97, 101, 85, 90, 140]
peak = rain.index(max(rain))

fig, ax = plt.subplots(figsize=(7, 4))
ax.bar(months, rain, color=["#9db4c0"] * len(rain))
ax.patches[peak].set_color("#2a5a8c")
ax.annotate(f"wettest: {rain[peak]} mm", xy=(peak, rain[peak]), xytext=(peak - 2.5, rain[peak] + 5),
            arrowprops={"arrowstyle": "->"})
ax.set_ylabel("Rain (mm)")
ax.set_ylim(0, 170)
ax.grid(axis="y", alpha=0.3)
fig.savefig("rain.png")
print("highlighted bar:", months[peak], "| bars drawn:", len(ax.patches))