import sys

TIMES = {"green": 2, "black": 4, "herbal": 6, "oolong": 3}

def brew_time(kind):
    """Minutes to brew a kind of tea, or None if unknown."""
    return TIMES.get(kind.strip().lower())

def main(argv=None):
    args = sys.argv[1:] if argv is None else argv
    if not args:
        print("usage: teatime KIND   (one of: " + ", ".join(sorted(TIMES)) + ")")
        return 1
    minutes = brew_time(args[0])
    if minutes is None:
        print(f"unknown tea {args[0]!r}")
        return 1
    print(f"Brew {args[0].lower()} tea for {minutes} minutes.")
    return 0

for argv in [["Black"], ["rooibos"], []]:
    print(f"$ teatime {' '.join(argv)}".rstrip(), "->", "exit", main(argv))