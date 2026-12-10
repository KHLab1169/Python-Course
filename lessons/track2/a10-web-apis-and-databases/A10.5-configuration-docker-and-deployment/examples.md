# Examples for A10.5

## Worked example: Settings that read the environment

Environment variables are always strings; the type hints convert them. Lists and dicts are read as JSON. The prefix stops your settings colliding with other programs' variables.

## Example 1: Typed settings from the environment, with validation

Each field read its `NOTES_` variable and was converted: "yes" became True and "4" an int, while the database URL kept its default. The secret prints as asterisks so it cannot leak into logs by accident. A broken environment fails immediately with every problem listed, instead of crashing later in the middle of a request.

## Example 2: A production-minded Dockerfile

Ordering matters: copying the requirements and installing them before the code means editing a source file only rebuilds the last layers, which takes seconds. The container runs as an unprivileged user, reports its health, and receives every secret at run time rather than baking it into the image.
