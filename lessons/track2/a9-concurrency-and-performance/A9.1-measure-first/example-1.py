import cProfile
import io
import pstats

def parse(lines):
    return [line.split(",") for line in lines]

def is_known(code, known):
    return code in known                      # known is a list: a linear search every time

def report(rows, known):
    return sum(1 for row in rows if is_known(row[0], known))

def main():
    lines = [f"C{i % 5000},x,y" for i in range(20_000)]
    known = [f"C{i}" for i in range(0, 5000, 2)]
    return report(parse(lines), known)

profiler = cProfile.Profile()
result = profiler.runcall(main)
stats = pstats.Stats(profiler, stream=io.StringIO())
rows = []
for (file, line, name), (cc, ncalls, tottime, cumtime, callers) in stats.stats.items():
    if name in {"parse", "is_known", "report", "main"}:
        rows.append((cumtime, name, ncalls, tottime))
total = max(r[0] for r in rows)
for cumtime, name, ncalls, tottime in sorted(rows, reverse=True):
    print(f"{name:9} calls={ncalls:>6}  share of total time: {'most' if tottime / total > 0.5 else 'some' if tottime / total > 0.05 else 'little'}")
print("matches:", result)