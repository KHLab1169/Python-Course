import tomllib


def check_project(text):
    try:
        data = tomllib.loads(text)
    except tomllib.TOMLDecodeError:
        raise ValueError("not valid TOML") from None
    project = data.get("project")
    if not isinstance(project, dict):
        raise ValueError("no [project] table")
    name = project.get("name")
    if not isinstance(name, str) or not name or not all(c.isalnum() or c in ".-_" for c in name):
        raise ValueError("bad name")
    if "version" not in project:
        raise ValueError("no version")
    scripts = project.get("scripts", {})
    for command, target in scripts.items():
        module, sep, func = target.partition(":")
        if not sep or not module or not func or ":" in func:
            raise ValueError(f"bad script {command}")
    return {"name": name, "version": project["version"], "scripts": dict(scripts)}
