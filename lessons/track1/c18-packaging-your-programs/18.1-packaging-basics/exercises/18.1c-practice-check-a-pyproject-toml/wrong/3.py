import tomllib


def check_project(text):
    try:
        data = tomllib.loads(text)
    except tomllib.TOMLDecodeError:
        raise ValueError("not valid TOML") from None
    project = data.get("project")
    if not isinstance(project, dict):
        raise ValueError("no [project] table")
    problems = []
    name = project.get("name")
    if not isinstance(name, str) or not name or not all(c.isalnum() or c in ".-_" for c in name):
        problems.append("bad name")
    if "version" not in project:
        problems.append("no version")
    scripts = project.get("scripts", {})
    for command, target in scripts.items():
        if ":" not in target:
            problems.append(f"bad script {command}")
    if problems:
        raise ValueError("; ".join(problems))
    return {"name": name, "version": project["version"], "scripts": dict(scripts)}
