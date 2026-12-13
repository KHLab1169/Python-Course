from collections import Counter, defaultdict

readings = [
    ("Montreal", -3), ("Toronto", 2), ("Montreal", -8), ("Vancouver", 7),
    ("Toronto", -1), ("Montreal", 1), ("Vancouver", 9), ("Toronto", 4),
]


def summarise(readings):
    by_city = defaultdict(list)
    for city, temp in readings:
        by_city[city].append(temp)
    counts = Counter(city for city, _ in readings)
    freezing = Counter(city for city, temp in readings if temp < 0)
    rows = []
    for city in sorted(by_city):
        temps = by_city[city]
        rows.append((city, counts[city], min(temps), max(temps),
                     sum(temps) / len(readings), freezing[city]))
    return rows


if __name__ == "__main__":
    print(f"{'City':<10}{'n':>3}{'min':>5}{'max':>5}{'mean':>7}{'below 0':>9}")
    for city, n, lo, hi, mean, cold in summarise(readings):
        print(f"{city:<10}{n:>3}{lo:>5}{hi:>5}{mean:>7.1f}{cold:>9}")
