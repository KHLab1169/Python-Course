from collections import Counter, defaultdict

log = ["GET /", "GET /about", "POST /login", "GET /", "GET /", "POST /login", "DELETE /item/3"]
methods = Counter(line.split()[0] for line in log)
print(methods.most_common(2), methods["PUT"], methods.total())

paths_by_method = defaultdict(set)
for line in log:
    method, path = line.split()
    paths_by_method[method].add(path)
print({m: sorted(p) for m, p in paths_by_method.items()})

monday, tuesday = Counter(tea=5, coffee=3), Counter(tea=2, cake=4)
print(monday + tuesday, monday - tuesday)