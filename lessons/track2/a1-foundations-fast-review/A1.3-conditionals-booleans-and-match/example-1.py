def describe(items, name=None):
    label = name or "unnamed"
    if not items:
        return f"{label}: empty"
    return f"{label}: {len(items)} item{'s' if len(items) != 1 else ''}"

print(describe([]), "|", describe([1], "cart"), "|", describe([1, 2, 3], ""))
print(0 or "default", "|", [] or None, "|", "a" and "b", "|", 0 and 1 / 0)
temp = 18
print("comfortable" if 16 <= temp < 24 else "not comfortable")