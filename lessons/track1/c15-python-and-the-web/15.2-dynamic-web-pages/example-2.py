from flask import Flask, redirect, render_template_string, request, url_for

app = Flask(__name__)
names = []

PAGE = """<form method="post"><input name="name"><button>Sign</button></form>
<ul>{% for n in names %}<li>{{ n }}</li>{% endfor %}</ul>"""

@app.route("/", methods=["GET", "POST"])
def guestbook():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        if name:
            names.append(name)
        return redirect(url_for("guestbook"))
    return render_template_string(PAGE, names=names)

client = app.test_client()
reply = client.post("/", data={"name": "Ada"})
print(reply.status_code, reply.headers["Location"])
client.post("/", data={"name": "  "})
client.post("/", data={"name": "Grace"})
print(client.get("/").get_data(as_text=True).split("<ul>")[1])