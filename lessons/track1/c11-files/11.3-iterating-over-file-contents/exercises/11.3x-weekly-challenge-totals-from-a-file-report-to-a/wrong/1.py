def totals(path):
    result = {}
    with open(path, encoding="utf-8") as f:
        for line in f:
            name, amount = line.strip().split(",")
            result[name.strip()] = float(amount)
    return result
def write_report(t, out_path):
    with open(out_path, "w", encoding="utf-8") as f:
        for name in sorted(t):
            f.write(f"{name}: {t[name]:.2f}\n")
