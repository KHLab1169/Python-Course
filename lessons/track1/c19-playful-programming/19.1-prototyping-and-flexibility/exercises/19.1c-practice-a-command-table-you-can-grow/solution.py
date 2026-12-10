def _add(n, arg):
    return n + int(arg)


def _sub(n, arg):
    return n - int(arg)


def _reset(n, arg):
    return 0


# name -> (function taking (counter, argument) and returning the new counter, needs a number?)
COMMANDS = {"add": (_add, True), "sub": (_sub, True), "reset": (_reset, False)}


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
            func, needs_number = COMMANDS[name]
            if needs_number and not arg.lstrip("-").isdigit():
                printed.append(f"bad number: {line.strip()}")
            else:
                counter = func(counter, arg)
    return printed
