def bump(version, part):
    pieces = version.split(".")
    if len(pieces) != 3 or not all(p.isdigit() for p in pieces):
        raise ValueError(version)
    major, minor, patch = (int(p) for p in pieces)
    if part == "major":
        return f"{major + 1}.{minor}.{patch}"
    if part == "minor":
        return f"{major}.{minor + 1}.{patch}"
    if part == "patch":
        return f"{major}.{minor}.{patch + 1}"
    raise ValueError(part)


def wheel_name(name, version):
    normal, last_sep = "", False
    for ch in name.lower():
        if ch in "-_.":
            if not last_sep:
                normal += "_"
            last_sep = True
        else:
            normal += ch
            last_sep = False
    return f"{normal}-{version}-py3-none-any.whl"
