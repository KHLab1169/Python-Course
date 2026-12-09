def bump(version, change):
    major, minor, patch = map(int, version.split("."))
    match change:
        case "breaking":
            return f"{major + 1}.0.0"
        case "feature":
            return f"{major}.{minor + 1}.0"
        case "fix":
            return f"{major}.{minor}.{patch + 1}"
    raise ValueError(f"unknown change type {change!r}")

version = "0.9.3"
for change in ["fix", "feature", "fix", "breaking", "feature"]:
    version = bump(version, change)
    print(f"{change:9} -> {version}")

print(sorted(["1.10.0", "1.2.0", "1.9.1"]), "as text")
print(sorted(["1.10.0", "1.2.0", "1.9.1"], key=lambda v: tuple(map(int, v.split(".")))), "as versions")