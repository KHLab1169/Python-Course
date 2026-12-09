def run(tests, add):
    for text, expected in tests:
        try:
            ok = add(text) == expected
        except Exception as error:
            ok = f"error: {error}"
        print(f"  add({text!r}) == {expected}: {'green' if ok is True else 'RED (' + str(ok) + ')'}")

tests = [("", 0), ("4", 4), ("1,2", 3), ("1\n2,3", 6)]

def add_v1(text):                     # green for the first two tests only
    return int(text) if text else 0

def add_v2(text):                     # handles commas
    return sum(int(x) for x in text.split(",")) if text else 0

def add_v3(text):                     # refactor: normalise separators, then sum
    numbers = text.replace("\n", ",").split(",")
    return sum(int(x) for x in numbers if x)

for version in (add_v1, add_v2, add_v3):
    print(version.__name__)
    run(tests, version)