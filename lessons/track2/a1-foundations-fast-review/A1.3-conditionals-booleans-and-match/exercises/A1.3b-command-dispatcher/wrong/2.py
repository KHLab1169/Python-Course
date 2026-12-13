def handle(command):
    match command.lower().split():
        case ["go", direction] if direction in ("north", "south", "east", "west"):
            print(f"You walk {direction}.")
        case ["go", *_]:
            return "Go where? Try north, south, east or west."
        case ["take", item]:
            return f"You pick up the {item}."
        case ["quit"] | ["exit"]:
            return "Goodbye."
        case []:
            return "Say something."
        case _:
            return f"I don't understand '{command}'."


if __name__ == "__main__":
    assert handle("go north") == "You walk north."
    assert handle("go up").startswith("Go where")
    assert handle("take lamp") == "You pick up the lamp."
    assert handle("QUIT") == "Goodbye."
    assert handle("") == "Say something."
    print(handle("dance wildly"))
