import csv


def read_series(path):
    """Read a CSV of date,value rows. Lines starting with # are comments."""
    dates, values = [], []
    with open(path, newline="") as f:
        for row in csv.reader(f):
            if not row or row[0].startswith("#"):
                continue                     # skip blank and comment lines
            dates.append(row[0])
            values.append(float(row[1]))
    return dates, values


if __name__ == "__main__":
    # Make a small sample file so the demo runs on its own
    with open("steps.csv", "w") as f:
        f.write("# daily steps, my phone\n2026-10-01,7200\n2026-10-02,9100\n")
        f.write("\n# a comment in the middle\n2026-10-03,4800\n")
    dates, values = read_series("steps.csv")
    print(dates)
    print(values)
    assert values == [7200.0, 9100.0, 4800.0]
