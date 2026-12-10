def bump(version, part):
    """The next MAJOR.MINOR.PATCH version."""
    pieces = version.split(".")
    if len(pieces) != 3 or not all(p.isdecimal() for p in pieces):
        raise ValueError(f"not a MAJOR.MINOR.PATCH version: {version!r}")
    major, minor, patch = (int(p) for p in pieces)
    if part == "major":
        return f"{major + 1}.0.0"
    if part == "minor":
        return f"{major}.{minor + 1}.0"
    if part == "patch":
        return f"{major}.{minor}.{patch + 1}"
    raise ValueError(f"part must be major, minor or patch, not {part!r}")


def wheel_name(name, version):
    """The file name of a pure-Python wheel."""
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
