# Package greetings

Turn your greetings module into an installable package with pyproject.toml and install it into a virtual environment.

## Hints

- Make a project folder with pyproject.toml at the top and your code in src/greetings/__init__.py.
- pyproject.toml needs a [build-system] table (requires setuptools, build-backend setuptools.build_meta) and a [project] table with at least name and version.
- Create and activate a virtual environment, run pip install -e . in the project folder, then import greetings from a different folder to prove it is installed.

## Explanation

pip reads pyproject.toml, asks setuptools to build the package, and installs it into the active virtual environment, so import greetings works from any folder. Testing from another folder matters: inside the project folder Python might find the code by accident. A common mistake is forgetting to activate the environment, which installs into the wrong Python.

## Checklist

- Turn your greetings module into an installable package with pyproject.toml and install it into a virtual environment
