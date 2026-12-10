pip install build
python -m build                  # or: uv build
ls dist/
# mytool-0.1.0-py3-none-any.whl   built package, installs by copying files
# mytool-0.1.0.tar.gz             source distribution, built on install

unzip -l dist/mytool-0.1.0-py3-none-any.whl   # check what is inside

python3 -m venv /tmp/clean-env              # outside the project folder
/tmp/clean-env/bin/pip install dist/mytool-0.1.0-py3-none-any.whl
cd /tmp && /tmp/clean-env/bin/mytool --version
# 0.1.0
