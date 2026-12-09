$ find . -type f | sort
./pyproject.toml
./src/tipsplit/__init__.py
./src/tipsplit/cli.py
$ uv build
Building source distribution...
Building wheel from source distribution...
Successfully built dist/tipsplit-0.1.0.tar.gz
Successfully built dist/tipsplit-0.1.0-py3-none-any.whl
$ unzip -l dist/tipsplit-0.1.0-py3-none-any.whl     # (file names only)
tipsplit/__init__.py
tipsplit/cli.py
tipsplit-0.1.0.dist-info/METADATA
tipsplit-0.1.0.dist-info/WHEEL
tipsplit-0.1.0.dist-info/entry_points.txt
tipsplit-0.1.0.dist-info/RECORD
$ python3 -m venv ~/tryit && ~/tryit/bin/pip install --quiet dist/tipsplit-0.1.0-py3-none-any.whl
$ ~/tryit/bin/tipsplit 84.50 3 --tip 18
3 people pay 33.24 each