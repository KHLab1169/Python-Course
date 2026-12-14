from flask import Flask, request
from markupsafe import escape

app = Flask(__name__)

@app.route("/")
def home():
    # request.args holds the values sent after ? in the address
    name = request.args.get("name", "stranger")
    return f"Hello, {escape(name)}!"   # escape: a visitor's text stays text

# The test client lets you try the app without starting a server.
client = app.test_client()
print(client.get("/").text)
print(client.get("/?name=Noor").text)
