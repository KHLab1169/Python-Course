from collections import Counter, defaultdict, namedtuple
from itertools import combinations, groupby

words = "red blue red green blue red".split()
print(Counter(words).most_common(2))

by_letter = defaultdict(list)
for w in ["apple", "avocado", "banana", "blueberry", "cherry"]:
    by_letter[w[0]].append(w)
print(dict(by_letter))

Point = namedtuple("Point", "x y")
p = Point(3, 4)
print(p, p.x + p.y)

players = ["Ada", "Ben", "Cy"]
print([f"{a} v {b}" for a, b in combinations(players, 2)])

scores = [("A", 90), ("A", 85), ("B", 70), ("B", 95)]
for team, rows in groupby(scores, key=lambda r: r[0]):
    print(team, [s for _, s in rows])