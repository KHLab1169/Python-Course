# app.py: a home page and a personal greeting page.
from flask import Flask
from markupsafe import escape   # installed together with Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
        <h1>Welcome</h1>
        <p>Try <a href="/hello/Ada">/hello/Ada</a> or put your own name in the address.</p>
    """

@app.route("/hello/<name>")         # <name> captures that part of the address
def hello(name):
    # escape() stops someone from putting HTML or scripts into the page through the address
    return f"<h1>Hello, {escape(name)}!</h1><p><a href='/'>Back home</a></p>"

if __name__ == "__main__":
    app.run(debug=True)             # then open http://127.0.0.1:5000 in a browser

# Run it with:  python app.py
# Visiting /hello/Ada shows:  Hello, Ada!
