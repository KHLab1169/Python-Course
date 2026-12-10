def totals(path):
    """Sum the amounts per name in a file of name,amount lines."""
    result = {}
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            name, amount = line.split(",")
            name = name.strip()
            result[name] = result.get(name, 0.0) + float(amount)
    return result


def write_report(totals_dict, out_path):
    """Write name: total lines in alphabetical order."""
    with open(out_path, "w", encoding="utf-8") as f:
        for name in sorted(totals_dict):
            f.write(f"{name}: {totals_dict[name]:.2f}\n")
