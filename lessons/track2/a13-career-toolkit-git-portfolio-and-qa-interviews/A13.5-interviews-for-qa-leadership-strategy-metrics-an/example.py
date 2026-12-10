releases = [
    {"name": "2.3", "found_before": 41, "found_after": 3, "hours_to_fix_after": [6, 30, 4]},
    {"name": "2.4", "found_before": 35, "found_after": 7, "hours_to_fix_after": [48, 12, 3, 72, 5, 9, 26]},
    {"name": "2.5", "found_before": 52, "found_after": 2, "hours_to_fix_after": [2, 8]},
]
runs, flaky_runs = 1240, 37

for r in releases:
    escape = r["found_after"] / (r["found_before"] + r["found_after"])
    mttr = sum(r["hours_to_fix_after"]) / len(r["hours_to_fix_after"])
    print(f"release {r['name']}: defect escape rate {escape:5.1%}, mean time to fix escapes {mttr:5.1f} h")
print(f"flaky test runs: {flaky_runs / runs:.1%} of CI runs (target: under 1%)")
worst = max(releases, key=lambda r: r["found_after"])
print(f"talking point: release {worst['name']} let the most defects escape; what changed in testing after it?")
