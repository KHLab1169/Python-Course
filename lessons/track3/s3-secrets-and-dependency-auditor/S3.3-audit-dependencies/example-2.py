import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import requests

ADVISORIES = {("jinja2", "3.1.2"): [{
    "id": "GHSA-h5c8-rqwp-cp95", "aliases": ["CVE-2024-22195"],
    "summary": "Jinja vulnerable to HTML attribute injection when using xmlattr filter",
    "affected": [{"ranges": [{"type": "ECOSYSTEM", "events": [{"introduced": "0"}, {"fixed": "3.1.3"}]}]}],
}]}

class FakeOSV(BaseHTTPRequestHandler):                 # stands in for https://api.osv.dev
    def do_POST(self):
        q = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        vulns = ADVISORIES.get((q["package"]["name"], q["version"]), [])
        self.send_response(200)
        self.end_headers()
        self.wfile.write(json.dumps({"vulns": vulns} if vulns else {}).encode())
    def log_message(self, *a):
        pass

server = ThreadingHTTPServer(("127.0.0.1", 0), FakeOSV)
threading.Thread(target=server.serve_forever, daemon=True).start()
API = f"http://127.0.0.1:{server.server_address[1]}/v1/query"
cache = {}

def check(name, version, api=API):
    if (name, version) in cache:
        return cache[(name, version)]
    try:
        r = requests.post(api, json={"package": {"name": name, "ecosystem": "PyPI"}, "version": version}, timeout=5)
        r.raise_for_status()
    except requests.RequestException as error:
        return f"WARNING: could not check ({type(error).__name__})"
    findings = []
    for v in r.json().get("vulns", []):
        fixed = [e["fixed"] for a in v["affected"] for rg in a["ranges"] for e in rg["events"] if "fixed" in e]
        findings.append(f"{v['id']} ({', '.join(v['aliases'])}): {v['summary']} -> upgrade to {fixed[0]}")
    cache[(name, version)] = findings
    return findings

for name, version in [("jinja2", "3.1.2"), ("requests", "2.31.0")]:
    print(name, version, check(name, version) or "no known vulnerabilities")
print("six 1.16.0 with the API down:", check("six", "1.16.0", api="http://127.0.0.1:9/v1/query"))
server.shutdown()