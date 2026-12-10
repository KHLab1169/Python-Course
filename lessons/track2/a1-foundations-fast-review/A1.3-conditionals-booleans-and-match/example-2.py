def handle(command):
    match command.split():
        case ["quit" | "exit"]:
            return "bye"
        case ["go", ("north" | "south" | "east" | "west") as direction]:
            return f"walking {direction}"
        case ["take", item, *more] if more:
            return f"taking {item} and {len(more)} more"
        case ["take", item]:
            return f"taking {item}"
        case []:
            return "say something"
        case _:
            return f"unknown: {command!r}"

for c in ["go north", "go up", "take lamp", "take lamp key rope", "exit", "", "dance"]:
    print(f"{c!r:22} -> {handle(c)}")