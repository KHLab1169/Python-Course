def _add(n, arg):
    return n + int(arg)


def _sub(n, arg):
    return n - int(arg)


def _reset(n, arg):
    return 0


COMMANDS = {"add": (_add, True), "sub": (_sub, True), "reset": (_reset, False)}


def run(lines):
    counter, printed = 0, []
    for line in lines:
        words = line.split()
        if not words:
            continue
        name, arg = words[0], (words[1] if len(words) > 1 else "")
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
