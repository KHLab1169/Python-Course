import timeit

setup = "words = ['tea'] * 20_000; known = list(range(3000)); known_set = set(known)"
cases = {
    "+= in a loop": "s = ''\nfor w in words: s += w",
    "''.join": "s = ''.join(words)",
    "x in list": "2999 in known",
    "x in set": "2999 in known_set",
}
best = {name: min(timeit.repeat(stmt, setup, number=200, repeat=5)) for name, stmt in cases.items()}
print("join beats += :", best["''.join"] < best["+= in a loop"])
print("set beats list by over 10x:", best["x in list"] > 10 * best["x in set"])