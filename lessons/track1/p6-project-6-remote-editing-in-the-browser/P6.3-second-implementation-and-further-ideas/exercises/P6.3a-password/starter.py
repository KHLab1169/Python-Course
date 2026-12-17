import os
from pathlib import Path
from flask import Flask, abort, request, render_template_string
from werkzeug.security import check_password_hash

PASSWORD_HASH = os.environ.get("EDITOR_PASSWORD_HASH")

app = Flask(__name__)
FOLDER = Path("files").resolve()
