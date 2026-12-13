things = ["hello", [1, 2], 42, {"a": 1}, "bye", (1, 2)]
for thing in things:
    if isinstance(thing, str):
        print(f"{thing!r:12} string=True append={hasattr(thing, 'append')}")
