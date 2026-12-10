def bump(version, part):
    major, minor, patch = (int(p) for p in version.split("."))
    if part == "major":
        return f"{major + 1}.0.0"
    if part == "minor":
        return f"{major}.{minor + 1}.0"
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
