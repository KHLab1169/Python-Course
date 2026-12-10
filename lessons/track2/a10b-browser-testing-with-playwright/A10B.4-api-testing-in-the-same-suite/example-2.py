import threading
from flask import Flask, jsonify, request
from playwright.sync_api import sync_playwright
from werkzeug.serving import make_server

app = Flask(__name__)

@app.post("/api/echo")
def echo():
    body = request.get_json()
    return jsonify(received=body, length=len(body.get("text", ""))), 201

server = make_server("127.0.0.1", 0, app)
threading.Thread(target=server.serve_forever, daemon=True).start()

with sync_playwright() as p:
    api = p.request.new_context(base_url=f"http://127.0.0.1:{server.port}")
    r = api.post("/api/echo", data={"text": "hello"}, headers={"X-Test": "yes"})
    print(r.status, r.ok, r.headers["content-type"])
    print(r.json())
    print(api.get("/missing").status)
    api.dispose()
server.shutdown()