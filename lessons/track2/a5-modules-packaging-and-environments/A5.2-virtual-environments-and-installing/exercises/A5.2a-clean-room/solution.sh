python3 -m venv .venv
source .venv/bin/activate
pip install requests
pip freeze > requirements.txt
cat requirements.txt
# certifi==...
# charset-normalizer==...
# idna==...
# requests==...
# urllib3==...

deactivate
rm -rf .venv                     # the environment is disposable

python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt  # same versions as before
python -c "import requests; print(requests.__version__)"
pip freeze | diff - requirements.txt && echo "identical"
