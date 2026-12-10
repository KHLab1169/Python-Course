# Score each option 1-5 per criterion; weights say what matters to you.
weights = {"uses my strengths": 3, "portfolio value for target jobs": 3,
           "fits 4-6 weeks": 2, "I will enjoy it": 2}
scores = {
    "Web API service":     {"uses my strengths": 4, "portfolio value for target jobs": 5,
                            "fits 4-6 weeks": 4, "I will enjoy it": 3},
    "Data analysis":       {"uses my strengths": 3, "portfolio value for target jobs": 3,
                            "fits 4-6 weeks": 5, "I will enjoy it": 4},
    "Automation toolchain": {"uses my strengths": 5, "portfolio value for target jobs": 4,
                             "fits 4-6 weeks": 3, "I will enjoy it": 4},
}
total = {name: sum(weights[c] * s for c, s in crit.items()) for name, crit in scores.items()}
best = max(total.values())
for name, score in sorted(total.items(), key=lambda kv: -kv[1]):
    print(f"{name:<22}{score:>3}  {'#' * score}")
print("close call" if sorted(total.values())[-2] >= best - 3 else "clear winner")
