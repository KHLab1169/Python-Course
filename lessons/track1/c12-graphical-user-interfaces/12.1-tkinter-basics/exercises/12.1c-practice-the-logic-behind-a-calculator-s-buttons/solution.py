def press(display, key):
    """The new display text after pressing key."""
    if key == "C":
        return "0"
    if key == "<":
        return display[:-1] or "0"
    if key == ".":
        return display if "." in display else display + "."
    if key in "0123456789" and len(key) == 1:
        return key if display == "0" else display + key
    return display
