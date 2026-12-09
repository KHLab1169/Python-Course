$ python3 -m venv .venv
$ source .venv/bin/activate
(.venv) $ which python
~/tipcalc/.venv/bin/python
(.venv) $ python -m pip install --quiet requests==2.32.3
(.venv) $ python -m pip freeze
certifi==2026.10.23
charset-normalizer==3.5.2
idna==3.20
requests==2.32.3
urllib3==2.8.0
(.venv) $ python -m pip freeze > requirements.txt
(.venv) $ deactivate
$ which python
/usr/local/bin/python