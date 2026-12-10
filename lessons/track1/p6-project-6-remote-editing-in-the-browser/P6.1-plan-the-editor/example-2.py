from flask import Flask, request, render_template_string

app = Flask(__name__)

FORM = """<form action="/preview" method="post">
  <textarea name="text">{{ text }}</textarea>
  <button>Preview</button>
</form>"""

@app.route("/")
def edit():
    return render_template_string(FORM, text="Fish & chips <today>")

@app.route("/preview", methods=["POST"])
def preview():
    text = request.form["text"]
    return render_template_string("<p>You wrote {{ n }} characters:</p><pre>{{ text }}</pre>", n=len(text), text=text)

client = app.test_client()
print(client.get("/").text)
print(client.post("/preview", data={"text": "<b>bold?</b>"}).text)