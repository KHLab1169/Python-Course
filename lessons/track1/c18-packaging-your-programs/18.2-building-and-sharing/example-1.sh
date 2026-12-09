$ cd teatime
$ python -m pip install build
$ python -m build
...
Successfully built teatime-0.1.0.tar.gz and teatime-0.1.0-py3-none-any.whl
$ ls dist
teatime-0.1.0-py3-none-any.whl
teatime-0.1.0.tar.gz
$ python -m venv /tmp/tryit && source /tmp/tryit/bin/activate
(tryit) $ pip install dist/teatime-0.1.0-py3-none-any.whl
...
Successfully installed teatime-0.1.0
(tryit) $ teatime green
Brew green tea for 2 minutes.