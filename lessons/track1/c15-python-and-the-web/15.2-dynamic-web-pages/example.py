from flask import Flask

app = Flask(__name__)                 # the web application

@app.route("/")                       # this function answers requests for "/"
def home():
    return "<h1>Hello from Flask</h1>"

# Ask the app for a page without starting a real server:
client = app.test_client()
response = client.get("/")
print(response.status_code)
print(response.get_data(as_text=True))
