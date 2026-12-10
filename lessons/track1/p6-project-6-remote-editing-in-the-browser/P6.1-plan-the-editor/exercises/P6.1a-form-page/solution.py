from flask import Flask

app = Flask(__name__)

# The whole page as one string. method="post" sends the field
# in the body of the request instead of in the address.
FORM = """<!doctype html>
<title>Remote editor</title>
<h1>Remote editor</h1>
<form action="/edit" method="post">
  <label>File name: <input name="filename"></label>
  <button>Open</button>
</form>
"""

@app.route("/")
def index():
    return FORM

if __name__ == "__main__":
    # Start the development server, then visit http://127.0.0.1:5000
    app.run(debug=True)
