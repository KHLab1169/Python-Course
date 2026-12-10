# Clean room

Create a venv, install requests, freeze, delete the venv and rebuild it from the file.

## Hints

- pip freeze prints every installed package with its exact version. Redirect it to requirements.txt.
- Delete the environment completely with rm -rf .venv, then create a new one.
- pip install -r requirements.txt reinstalls the same versions. Check with a one-line python -c import.

## Explanation

requirements.txt is the recipe and .venv is the meal: you can always cook it again. pip freeze pins requests and its dependencies, so the rebuild matches exactly. Freezing captures everything installed, including tools you added by hand, so freeze from a clean environment.

## Checklist

- Create a venv, install requests, freeze, delete the venv and rebuild it from the file
