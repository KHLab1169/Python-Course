def alerts(lines):
    found = []
    for line in lines:
        level = line.split()[0]
        if level == "ERROR" or level == "CRITICAL" or level == "FATAL":
            if not line.endswith("(ignored)"):
                found.append(line)
    return found
