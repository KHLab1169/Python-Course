# guestbook.py: visitors sign with their name; everyone who signed is listed.
from flask import Flask, redirect, render_template_string, request, url_for

app = Flask(__name__)
names = []   # kept in memory, so the list is empty again after a restart

PAGE = """<!doctype html>
<title>Guestbook</title>
<h1>Guestbook</h1>
<form method="post">
  <label>Your name <input name="name" required></label>
  <button>Sign</button>
</form>
<h2>Signed so far</h2>
<ul>
{% for name in names %}  <li>{{ name }}</li>
{% else %}  <li>No one yet. Be the first!</li>
{% endfor %}</ul>
"""

@app.route("/", methods=["GET", "POST"])
def guestbook():
    if request.method == "POST":                     # the form was submitted
        name = request.form.get("name", "").strip()
        if name:
            names.append(name)
        return redirect(url_for("guestbook"))        # go back to the page with a fresh GET
    return render_template_string(PAGE, names=names) # {{ name }} is escaped automatically

if __name__ == "__main__":
    app.run(debug=True)
