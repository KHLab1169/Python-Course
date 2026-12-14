# Uses notes/ from lesson A10A.2.
# --- main.py ---
from flask import current_app

from notes import create_app

app = create_app()
try:
    current_app.config["NOTES_PER_PAGE"]
except RuntimeError as error:
    print("RuntimeError:", str(error).splitlines()[0])

with app.app_context():
    print("Inside the context:", current_app.name, current_app.config["NOTES_PER_PAGE"])
