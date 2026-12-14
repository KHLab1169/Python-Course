def handle(command):
    match command.lower().split():
        case ["go", direction] if direction in ("north", "south", "east", "west"):
            return f"You walk {direction}."
        case ["go", *_]:
            return "Go where? Try north, south, east or west."
        case ["quit"] | ["exit"]:
            return "Goodbye."
        case []:
            return "Say something."
        case _:
            return f"I don't understand '{command}'."
