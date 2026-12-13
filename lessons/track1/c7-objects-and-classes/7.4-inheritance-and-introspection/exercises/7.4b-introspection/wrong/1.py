things = ["hello", [1, 2], 42, {"a": 1}, "bye", (1, 2)]
for thing in things:
    is_text = type(thing) == str
    can_append = type(thing) == list
    print(f"{thing!r:12} string={is_text} append={can_append}")
