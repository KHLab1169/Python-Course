COMMANDS = {"add": None, "sub": None, "reset": None}


def run(lines):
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
        elif name == "reset":
            counter = 0
        elif not arg.lstrip("-").isdigit():
            printed.append(f"bad number: {line.strip()}")
        elif name == "add":
            counter += int(arg)
        else:
            counter -= int(arg)
    return printed
