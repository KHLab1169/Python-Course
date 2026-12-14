# pip install flask, then run: python example.py
import os
import socket

from flask import Flask

app = Flask(__name__)


@app.get("/")
def hello():
    pod = os.environ.get("HOSTNAME") or socket.gethostname()
    return {"message": "Hello from Kubernetes", "pod": pod, "version": os.environ.get("APP_VERSION", "dev")}


@app.get("/healthz")
def healthz():
    return {"status": "ok"}


if __name__ == "__main__":
    os.environ["HOSTNAME"] = "greeter-7d9c5b6f4-x2k8p"  # what Kubernetes would set
    client = app.test_client()
    print(client.get("/").get_json())
    print(client.get("/healthz").get_json())
