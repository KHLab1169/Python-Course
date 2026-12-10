from itertools import accumulate, batched, groupby, pairwise, combinations

sales = [("mon", "tea", 3), ("tue", "cake", 2), ("mon", "cake", 5), ("tue", "tea", 4), ("mon", "tea", 1)]
by_day = sorted(sales, key=lambda s: s[0])
for day, rows in groupby(by_day, key=lambda s: s[0]):
    print(day, sum(qty for _, _, qty in rows))
print([k for k, _ in groupby("aaabccaa")], "- unsorted: only neighbours group")

temps = [12, 15, 14, 19, 18, 22]
print([b - a for a, b in pairwise(temps)], list(accumulate(temps, max)))
print(list(batched(range(7), 3)), list(combinations("ABC", 2)))