COMMANDS = {}


def run(lines):
    counter, printed = 0, []
    for line in lines:
        words = line.strip().split()
        if not words:
            continue
        name = words[0].lower()
        if name == "show":
            printed.append(str(counter))
        elif name == "add":
            counter += int(words[1])
        elif name == "sub":
            counter -= int(words[1])
        elif name == "reset":
            counter = 0
        else:
            printed.append(f"unknown: {words[0]}")
    return printed
