import tomllib

text = """
[project]
name = "shiftboard"
version = "0.3.0"
requires-python = ">=3.11"
dependencies = ["requests>=2.31", "pydantic>=2,<3"]

[project.optional-dependencies]
test = ["pytest>=8"]

[project.scripts]
shiftboard = "shiftboard.cli:main"

[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"
"""
data = tomllib.loads(text)
project = data["project"]
print(project["name"], project["version"], "needs Python", project["requires-python"])
print("runtime:", project["dependencies"])
print("test extra:", project["optional-dependencies"]["test"])
print("command:", list(project["scripts"]))
print("built with:", data["build-system"]["build-backend"])
