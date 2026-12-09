import matplotlib

matplotlib.use("Agg")  # draw to files, no window
import matplotlib.pyplot as plt

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
signups = [120, 135, 160, 210, 260, 330]
growth = signups[-1] / signups[0] - 1

fig, ax = plt.subplots(figsize=(7, 4))
ax.plot(months, signups, marker="o", color="#2A5A8C")
ax.set_title(f"Sign-ups grew {growth:.0%} in six months")  # the title states the finding
ax.set_ylabel("New sign-ups")
ax.set_ylim(0, None)               # start at zero so growth isn't exaggerated
ax.spines[["top", "right"]].set_visible(False)
ax.annotate(f"{signups[-1]}", (5, signups[-1]), textcoords="offset points", xytext=(6, 0), va="center")
fig.tight_layout()
fig.savefig("signups.png", dpi=150)
print("saved signups.png")
