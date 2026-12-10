def bump(version, part):
    pieces = version.split(".")
    if len(pieces) != 3 or not all(p.isdigit() for p in pieces):
        raise ValueError(version)
    major, minor, patch = (int(p) for p in pieces)
    if part == "major":
        return f"{major + 1}.0.0"
    if part == "minor":
        return f"{major}.{minor + 1}.0"
    if part == "patch":
        return f"{major}.{minor}.{patch + 1}"
    raise ValueError(part)


def wheel_name(name, version):
    return f"{name.replace('-', '_')}-{version}-py3-none-any.whl"
