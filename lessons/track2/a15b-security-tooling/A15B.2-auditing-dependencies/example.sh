# requirements.txt pins what the app installs:
#   flask==3.1.0
#   requests==2.32.3
#   jinja2==3.1.4
pip install pip-audit
pip-audit -r requirements.txt
echo $?
