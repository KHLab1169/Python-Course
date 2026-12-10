results = {
    "pricing (pure functions)": {"coverage": 100, "mutation": 0.92, "seconds": 1.8},
    "csv parser": {"coverage": 94, "mutation": 0.81, "seconds": 3.1},
    "scheduler (time and I/O)": {"coverage": 72, "mutation": 0.55, "seconds": 6.4},
}

lines = ["| module | coverage % | mutation score | run time |", "|---|---:|---:|---:|"]
for name, r in sorted(results.items(), key=lambda kv: -kv[1]["mutation"]):
    lines.append(f"| {name} | {r['coverage']} | {r['mutation']:.2f} | {r['seconds']:.1f} s |")
print("\n".join(lines))
weakest = min(results, key=lambda n: results[n]["mutation"])
print(f"\nLimitation to state in the README: {weakest} is the weakest area.")
