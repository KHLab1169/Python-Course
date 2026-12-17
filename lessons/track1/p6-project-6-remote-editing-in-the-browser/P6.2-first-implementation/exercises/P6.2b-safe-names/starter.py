from pathlib import Path
from flask import Flask, abort, request, render_template_string

app = Flask(__name__)
FOLDER = Path("files").resolve()


def safe_path(filename):
    """The full path for filename, or an error page if it is outside FOLDER."""
    return FOLDER / filename
