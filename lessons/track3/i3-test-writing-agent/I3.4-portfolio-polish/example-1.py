import statistics

runs = {
    "pricing (pure)":      [(100, 0.95, 4, 0.04), (100, 0.92, 5, 0.05), (97, 0.90, 4, 0.04)],
    "csv parser":          [(94, 0.81, 7, 0.09), (91, 0.78, 9, 0.11), (95, 0.83, 7, 0.08)],
    "scheduler (time/IO)": [(72, 0.55, 12, 0.19), (78, 0.61, 12, 0.21), (69, 0.50, 12, 0.18)],
}
baseline = {"pricing (pure)": (88, 0.70), "csv parser": (63, 0.41), "scheduler (time/IO)": (40, 0.22)}

def cell(values, fmt):
    return f"{fmt(statistics.median(values))} ({fmt(min(values))}–{fmt(max(values))})"

print("| module | coverage % | mutation score | steps | cost $ | one-shot baseline |")
print("|---|---:|---:|---:|---:|---:|")
for module, rs in runs.items():
    cov, mut, steps, cost = zip(*rs)
    b_cov, b_mut = baseline[module]
    print(f"| {module} | {cell(cov, lambda v: f'{v:.0f}')} | {cell(mut, lambda v: f'{v:.2f}')} | "
          f"{statistics.median(steps):.0f} | {statistics.median(cost):.2f} | {b_cov}% / {b_mut:.2f} |")