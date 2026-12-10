# guestbook.py with a JSON API added.
from flask import Flask, jsonify, redirect, render_template_string, request, url_for

app = Flask(__name__)
names = []

PAGE = """<!doctype html>
<title>Guestbook</title>
<h1>Guestbook</h1>
<form method="post">
  <label>Your name <input name="name" required></label>
  <button>Sign</button>
</form>
<ul>
{% for name in names %}  <li>{{ name }}</li>
{% endfor %}</ul>
<p>Programs can read the list at <a href="/api/names">/api/names</a>.</p>
"""

@app.route("/", methods=["GET", "POST"])
def guestbook():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        if name:
            names.append(name)
        return redirect(url_for("guestbook"))
    return render_template_string(PAGE, names=names)

@app.route("/api/names")
def api_names():
    # jsonify turns Python data into a JSON response with the right Content-Type
    return jsonify({"count": len(names), "names": names})

if __name__ == "__main__":
    app.run(debug=True)

# Another program can now read the guestbook:
#   requests.get("http://127.0.0.1:5000/api/names").json()
#   -> {'count': 2, 'names': ['Ada', 'Grace']}
