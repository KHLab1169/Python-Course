# pip install flask, then run: python example-1.py
from flask import Flask, abort, url_for

app = Flask(__name__)
NOTES = {1: "Buy oolong", 2: "Call the plumber"}


@app.get("/notes/<int:note_id>")
def note(note_id):
    if note_id not in NOTES:
        abort(404)
    return {"id": note_id, "text": NOTES[note_id]}  # a dict is sent as JSON


@app.errorhandler(404)
def not_found(error):
    return {"error": "not found"}, 404


client = app.test_client()
for address in ["/notes/1", "/notes/9", "/notes/abc"]:
    r = client.get(address)
    print(address, r.status_code, r.get_json())

with app.test_request_context():
    print("url_for:", url_for("note", note_id=2))
