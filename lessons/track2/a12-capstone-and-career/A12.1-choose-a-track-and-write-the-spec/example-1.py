features = [
    ("add and list shifts", 3, "must"),
    ("reject overlapping shifts", 2, "must"),
    ("split tips by hours", 3, "must"),
    ("browser tests for the main journeys", 3, "must"),
    ("CI with lint, types and tests", 1, "must"),
    ("user accounts and login", 5, "should"),
    ("export schedule to PDF", 3, "could"),
    ("mobile app", 13, "could"),
]
available_days = 24
budget = available_days / 2                     # plan for half: everything takes longer
plan, total = [], 0
for name, days, priority in sorted(features, key=lambda f: ["must", "should", "could"].index(f[2])):
    if total + days <= budget:
        plan.append(name)
        total += days
print(f"budget {budget:.0f} of {available_days} days, planned {total}:")
for name in plan:
    print("  IN ", name)
for name, days, _ in features:
    if name not in plan:
        print("  OUT", f"{name} ({days} days) -> non-goal for v1")