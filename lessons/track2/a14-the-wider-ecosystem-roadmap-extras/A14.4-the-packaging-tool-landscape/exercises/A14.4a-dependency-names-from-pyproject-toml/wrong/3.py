import re
import tomllib

NAME = re.compile(r"^\s*([A-Za-z0-9][A-Za-z0-9._-]*)")


def normalize(name):
    """PEP 503: lower case, and every run of -, _ and . becomes one -."""
    return re.sub(r"[-_.]+", "-", name).lower()


def dependency_names(toml_text, extras=False):
    """Return the sorted, normalised names of a project's dependencies."""
    data = tomllib.loads(toml_text)
    project = data.get("project", {})
    reqs = list(project.get("dependencies", []))
    if extras:
        for group in project.get("optional-dependencies", {}).values():
            reqs.extend(group)
    names = []
    for req in reqs:
        m = NAME.match(req)
        if m:
            names.append(normalize(m.group(1)))
    return sorted(names)
