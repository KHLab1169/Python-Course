def alerts(lines):
    found = []
    for line in lines:
        level = line.split()[0]
        if level in ("ERROR", "CRITICAL", "FATAL") and not line.endswith("(ignored)"):
            found.append(line)
    return found
