# Set up one project three ways

On your computer, create the same small project (one dependency, such as requests, and pytest for development) with three tools: pip with venv and a requirements file, uv (uv init, uv add, uv run pytest), and either Poetry or PDM. For each, note the files it creates, the command that installs everything on a fresh machine, and how it pins exact versions. Finish with three sentences on which you would pick for a new team project and why.

## Hints

- Run each tool in its own empty folder so the files it creates are easy to see.
- Look for three things: where dependencies are declared (pyproject.toml or requirements.txt), where exact versions are pinned (a lock file), and the one command a teammate runs on a fresh clone.
- Time a fresh install with each tool; uv is usually several times faster than pip.

## Explanation

Every team picks a different tool, so being able to read and run any of them on day one matters more than having a favourite.

## Checklist

- The same project was set up with pip and venv, uv, and Poetry or PDM
- For each tool: the files it creates and the fresh-machine install command
- Explains where exact versions are pinned (requirements file or lock file)
- A justified choice for a new team project
