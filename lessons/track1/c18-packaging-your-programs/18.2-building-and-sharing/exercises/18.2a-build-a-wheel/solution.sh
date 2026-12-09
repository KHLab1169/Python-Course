# In the greetings project folder from chapter 18.1:
$ pip install build
$ python -m build
...
Successfully built greetings-0.1.0.tar.gz and greetings-0.1.0-py3-none-any.whl
$ ls dist
greetings-0.1.0-py3-none-any.whl  greetings-0.1.0.tar.gz

# Install the wheel into a brand-new environment somewhere else:
$ cd ~
$ python -m venv fresh-env
$ source fresh-env/bin/activate       # Windows: fresh-env\Scripts\activate
(fresh-env) $ pip install ~/greetings-project/dist/greetings-0.1.0-py3-none-any.whl
(fresh-env) $ greet Ada
Hello, Ada!

# Optional: share it on TestPyPI, the practice copy of PyPI.
# 1. Create an account at https://test.pypi.org and an API token.
# 2. Pick a unique name in pyproject.toml (greetings is surely taken), e.g. greetings-yourname, and rebuild.
$ pip install twine
$ twine upload --repository testpypi dist/*
# 3. Anyone can then install it with:
$ pip install --index-url https://test.pypi.org/simple/ greetings-yourname
