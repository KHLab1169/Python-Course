def totals(path):
    result = {}
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            name, amount = line.split(",")
            result[name.strip()] = result.get(name.strip(), 0.0) + float(amount)
    return result
def write_report(t, out_path):
    with open(out_path, "w", encoding="utf-8") as f:
        for name in t:
            f.write(f"{name}: {t[name]}\n")
