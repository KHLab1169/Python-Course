# pip install flask, then run: python try_it.py
# --- app.py ---
from flask import Flask, flash, redirect, render_template, request, url_for

app = Flask(__name__)
app.secret_key = "dev-only-change-me"  # signs the session cookie that carries flash messages
TEAS = ["green", "oolong", "black"]


@app.route("/order", methods=["GET", "POST"])
def order():
    form = {"name": "", "tea": "green", "cups": "1"}
    errors = {}
    if request.method == "POST":
        form = {key: request.form.get(key, "").strip() for key in form}
        if not form["name"]:
            errors["name"] = "Please enter your name."
        if form["tea"] not in TEAS:
            errors["tea"] = "Choose a tea from the list."
        if not form["cups"].isdigit() or not 1 <= int(form["cups"]) <= 10:
            errors["cups"] = "Cups must be a whole number from 1 to 10."
        if not errors:
            flash(f"Thanks, {form['name']}: {form['cups']} cups of {form['tea']} on the way.")
            return redirect(url_for("thanks"))
        return render_template("order.html", form=form, errors=errors, teas=TEAS), 400
    return render_template("order.html", form=form, errors=errors, teas=TEAS)


@app.get("/thanks")
def thanks():
    return render_template("thanks.html")


# --- templates/base.html ---
<!doctype html>
<html lang="en">
<head><meta charset="utf-8"><title>{% block title %}Tea shop{% endblock %}</title></head>
<body>
  {% for message in get_flashed_messages() %}<p class="flash">{{ message }}</p>{% endfor %}
  {% block content %}{% endblock %}
</body>
</html>
# --- templates/order.html ---
{% extends "base.html" %}
{% block content %}
<h1>Order tea</h1>
<form method="post" action="{{ url_for('order') }}">
  <label>Name <input name="name" value="{{ form.name }}"></label>
  {% if errors.name %}<p class="error">{{ errors.name }}</p>{% endif %}
  <label>Tea <select name="tea">
    {% for tea in teas %}<option {% if tea == form.tea %}selected{% endif %}>{{ tea }}</option>{% endfor %}
  </select></label>
  {% if errors.tea %}<p class="error">{{ errors.tea }}</p>{% endif %}
  <label>Cups <input name="cups" value="{{ form.cups }}"></label>
  {% if errors.cups %}<p class="error">{{ errors.cups }}</p>{% endif %}
  <button>Order</button>
</form>
{% endblock %}
# --- templates/thanks.html ---
{% extends "base.html" %}
{% block content %}<p><a href="{{ url_for('order') }}">Order more</a></p>{% endblock %}
# --- try_it.py ---
import re

from app import app

client = app.test_client()


def lines(html, css_class):
    return re.findall(rf'<p class="{css_class}">(.*?)</p>', html)


print("GET /order:", client.get("/order").status_code)

r = client.post("/order", data={"name": "", "tea": "green", "cups": "12"})
print("Wrong order:", r.status_code, lines(r.text, "error"))
print("Cups kept in the form:", 'value="12"' in r.text)

r = client.post("/order", data={"name": "<b>Ada</b>", "tea": "oolong", "cups": "2"})
print("Good order:", r.status_code, "to", r.headers["Location"])
print("First visit:", lines(client.get("/thanks").text, "flash"))
print("Second visit:", lines(client.get("/thanks").text, "flash"))
