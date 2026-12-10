from flask import Flask, render_template_string, request

app = Flask(__name__)

PAGE = "<h1>Hello, {{ name }}!</h1><p>You asked for {{ count }} cups.</p>"

@app.route("/")
def home():
    return "<h1>Tea shop</h1>"

@app.route("/hello/<name>")
def hello(name):
    cups = request.args.get("cups", "1")
    return render_template_string(PAGE, name=name, count=cups)

client = app.test_client()                 # call the app without a browser
print(client.get("/").get_data(as_text=True))
print(client.get("/hello/Ada?cups=3").get_data(as_text=True))
print(client.get("/hello/Ben", query_string={"cups": "<script>alert(1)</script>"}).get_data(as_text=True))
print(client.get("/nowhere").status_code)