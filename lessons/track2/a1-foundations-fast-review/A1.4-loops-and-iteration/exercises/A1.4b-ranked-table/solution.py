names = ["Ada", "Grace", "Linus", "Guido", "Margaret"]
scores = [91, 98, 78, 95, 88]


def ranked_table(names, scores):
    width = 4
    for name in names:
        width = max(width, len(name))
    lines = [f"{'Rank':<5}{'Name':<{width + 2}}{'Score':>5}"]
    pairs = sorted(zip(scores, names), reverse=True)
    for rank, (score, name) in enumerate(pairs, start=1):
        lines.append(f"{rank:<5}{name:<{width + 2}}{score:>5}")
    return "\n".join(lines)


if __name__ == "__main__":
    print(ranked_table(names, scores))