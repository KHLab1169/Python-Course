def add(counter, arg):
    return counter + int(arg)


def sub(counter, arg):
    return counter - int(arg)


def reset(counter, arg):
    return 0


# name -> function taking (counter, argument text) and returning the new counter. int() raises
# ValueError for a missing or non-numeric argument.
COMMANDS = {"add": add, "sub": sub, "reset": reset}


def run(lines):
    """Run counter commands; return what was printed."""
    counter, printed = 0, []
    for line in lines:
        words = line.strip().split()
        if not words:
            continue
        name, arg = words[0].lower(), (words[1] if len(words) > 1 else "")
        if name == "show":
            printed.append(str(counter))
        elif name not in COMMANDS:
            printed.append(f"unknown: {words[0]}")
        else:
            try:
                counter = COMMANDS[name](counter, arg)
            except ValueError:
                printed.append(f"bad number: {line.strip()}")
    return printed
