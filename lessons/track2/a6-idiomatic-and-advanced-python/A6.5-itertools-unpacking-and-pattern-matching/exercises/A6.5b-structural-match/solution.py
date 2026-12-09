def handle(event):
    match event:
        case ("move", int(x), int(y)) if x >= 0 and y >= 0:
            return f"move to ({x}, {y})"
        case ("move", _, _):
            return "move rejected: negative or non-integer coordinates"
        case {"type": "click", "pos": (x, y), "button": "right"}:
            return f"right click at ({x}, {y})"
        case {"type": "click", "pos": (x, y)}:
            return f"click at ({x}, {y})"
        case {"type": "key", "key": str(k)} if len(k) == 1:
            return f"key {k!r}"
        case _:
            return "unknown event"


if __name__ == "__main__":
    tests = [
        (("move", 3, 4), "move to (3, 4)"),
        (("move", -1, 4), "move rejected: negative or non-integer coordinates"),
        ({"type": "click", "pos": (10, 20)}, "click at (10, 20)"),
        ({"type": "click", "pos": (1, 2), "button": "right"}, "right click at (1, 2)"),
        ({"type": "key", "key": "q"}, "key 'q'"),
        ({"type": "scroll"}, "unknown event"),
    ]
    for event, expected in tests:
        assert handle(event) == expected, (event, handle(event))
        print(f"{event!r:50} -> {expected}")
