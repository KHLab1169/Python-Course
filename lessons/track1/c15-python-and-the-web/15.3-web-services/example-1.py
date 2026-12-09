import threading
import requests
from flask import Flask, request

api = Flask(__name__)

@api.route("/weather")
def weather():
    city = request.args.get("city", "")
    data = {"montreal": {"temp_c": -3, "sky": "snow"}, "toronto": {"temp_c": 1, "sky": "cloudy"}}
    if city.lower() not in data:
        return {"error": f"unknown city {city!r}"}, 404
    return {"city": city.title(), **data[city.lower()]}

import logging
logging.getLogger("werkzeug").setLevel(logging.ERROR)   # hide the server's request log
from werkzeug.serving import make_server
server = make_server("127.0.0.1", 0, api)
threading.Thread(target=server.serve_forever, daemon=True).start()
BASE = f"http://127.0.0.1:{server.server_port}"

for city in ["Montreal", "Atlantis"]:
    try:
        r = requests.get(f"{BASE}/weather", params={"city": city}, timeout=5)
        r.raise_for_status()
        info = r.json()
        print(f"{info['city']}: {info['temp_c']} °C, {info['sky']}")
    except requests.HTTPError:
        print(f"{city}: HTTP {r.status_code}, {r.json()['error']}")
server.shutdown()