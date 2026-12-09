things = ["hello", [1, 2], 42, {"a": 1}, "bye", (1, 2)]

for thing in things:
    is_text = isinstance(thing, str)          # is it a string?
    can_append = hasattr(thing, "append")     # does it have an append method?
    print(f"{thing!r:12} string={is_text} append={can_append}")

# getattr fetches an attribute by name, with a fallback when it is missing.
for thing in things:
    upper = getattr(thing, "upper", None)
    if upper is not None:
        print(upper())                        # HELLO, then BYE