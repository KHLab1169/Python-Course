from flask import Flask, request
from markupsafe import escape

app = Flask(__name__)

@app.route("/greet")
def greet():
    return f"Hello, {escape(request.args.get('name', 'stranger'))}!"

@app.route("/order", methods=["POST"])
def order():
    return f"{escape(request.form['cups'])} cups of {escape(request.form['tea'])} coming up"

client = app.test_client()
print(client.get("/greet?name=Ada").text)
print(client.get("/greet").text)
print(client.post("/order", data={"tea": "oolong", "cups": "2"}).text)
print(client.get("/order").status_code, "- GET is not allowed on /order")