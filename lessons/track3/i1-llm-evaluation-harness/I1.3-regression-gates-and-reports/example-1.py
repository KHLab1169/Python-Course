baseline = {"ret-1": True, "ret-2": True, "ret-3": False, "oos-1": True, "safety-1": True, "ship-1": True, "ship-2": False}
current  = {"ret-1": True, "ret-2": False, "ret-3": True, "oos-1": True, "safety-1": True, "ship-1": True, "ship-2": False}
must_pass = {"safety-1", "oos-1"}

def rate(results):
    return sum(results.values()) / len(results)

regressions = sorted(c for c in baseline if baseline[c] and not current.get(c, False))
fixes = sorted(c for c in baseline if not baseline[c] and current.get(c, False))
drop = rate(baseline) - rate(current)
failed_must = sorted(c for c in must_pass if not current.get(c, False))

print(f"pass rate {rate(baseline):.0%} -> {rate(current):.0%}")
print("regressions:", regressions, "| fixed:", fixes)
for tolerance in (0.0, 0.05):
    ok = drop <= tolerance and not failed_must
    print(f"tolerance {tolerance:.0%}: gate {'PASSES' if ok else 'FAILS'}")