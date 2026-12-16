# --- src/repo_auditor/deps.py ---
"""Read pinned dependencies from requirements.txt and pyproject.toml."""
import re
import tomllib
from dataclasses import dataclass
from pathlib import Path

PIN = re.compile(r"^([A-Za-z0-9][A-Za-z0-9._-]*)(?:\[[^\]]*\])?\s*==\s*([^\s;,]+)\s*$")
NAME = re.compile(r"^([A-Za-z0-9][A-Za-z0-9._-]*)")


@dataclass(frozen=True)
class Dependency:
    name: str
    version: str


def normalise(name: str) -> str:
    return re.sub(r"[-_.]+", "-", name).lower()


def parse_spec(spec: str) -> tuple[Dependency | None, str | None]:
    """Return (pinned dependency, None) or (None, unpinned name)."""
    spec = spec.split(";", 1)[0].strip()          # drop environment markers
    if m := PIN.match(spec):
        return Dependency(normalise(m.group(1)), m.group(2)), None
    if m := NAME.match(spec):
        return None, normalise(m.group(1))
    return None, None


def parse_requirements(text: str) -> tuple[list[Dependency], list[str]]:
    pinned, unpinned = [], []
    for line in text.splitlines():
        line = line.split(" #", 1)[0].strip()
        if not line or line.startswith(("#", "-")):  # comments, -r, -e, --hash options
            continue
        dep, loose = parse_spec(line)
        if dep:
            pinned.append(dep)
        elif loose:
            unpinned.append(loose)
    return pinned, unpinned


def parse_pyproject(text: str) -> tuple[list[Dependency], list[str]]:
    project = tomllib.loads(text).get("project", {})
    specs = list(project.get("dependencies", []))
    for extra in project.get("optional-dependencies", {}).values():
        specs.extend(extra)
    pinned, unpinned = [], []
    for spec in specs:
        dep, loose = parse_spec(spec)
        if dep:
            pinned.append(dep)
        elif loose:
            unpinned.append(loose)
    return pinned, unpinned


def find_dependencies(root: Path) -> tuple[list[Dependency], list[str]]:
    pinned: list[Dependency] = []
    unpinned: list[str] = []
    for name, parser in (("requirements.txt", parse_requirements), ("pyproject.toml", parse_pyproject)):
        path = root / name
        if path.exists():
            p, u = parser(path.read_text())
            pinned += p
            unpinned += u
    return sorted(set(pinned), key=lambda d: d.name), sorted(set(unpinned))

# --- src/repo_auditor/osv.py ---
"""Check pinned dependencies against the OSV vulnerability database."""
import json
import urllib.request
from dataclasses import dataclass
from pathlib import Path

from repo_auditor.deps import Dependency, normalise

OSV_URL = "https://api.osv.dev"


@dataclass(frozen=True)
class Vulnerability:
    package: str
    version: str
    id: str
    summary: str
    fixed: str | None


class OSVClient:
    def __init__(self, base_url: str = OSV_URL, cache_path: Path | None = None, timeout: float = 15) -> None:
        self.base_url = base_url.rstrip("/")
        self.cache_path = cache_path
        self.timeout = timeout
        self.cache: dict[str, object] = (
            json.loads(cache_path.read_text()) if cache_path and cache_path.exists() else {}
        )

    def _request(self, path: str, body: dict | None = None) -> dict:
        data = json.dumps(body).encode() if body is not None else None
        req = urllib.request.Request(self.base_url + path, data=data,
                                     headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=self.timeout) as resp:
            return json.load(resp)

    def _vuln(self, vuln_id: str) -> dict:
        key = f"vuln:{vuln_id}"
        if key not in self.cache:
            self.cache[key] = self._request(f"/v1/vulns/{vuln_id}")
        return self.cache[key]  # type: ignore[return-value]

    def check(self, deps: list[Dependency]) -> list[Vulnerability]:
        if not deps:
            return []
        queries = [{"package": {"name": d.name, "ecosystem": "PyPI"}, "version": d.version} for d in deps]
        results = [self._request("/v1/querybatch", {"queries": [q]})["results"][0] for q in queries]
        found = []
        for dep, result in zip(deps, results):
            for stub in result.get("vulns", []):
                full = self._vuln(stub["id"])
                found.append(Vulnerability(dep.name, dep.version, full["id"],
                                           full.get("summary", ""), first_fixed(full, dep.name)))
        self._save()
        return found

    def _save(self) -> None:
        if self.cache_path:
            self.cache_path.write_text(json.dumps(self.cache, indent=1))


def first_fixed(vuln: dict, package: str) -> str | None:
    for affected in vuln.get("affected", []):
        pkg = affected.get("package", {})
        if pkg.get("ecosystem") == "PyPI" and normalise(pkg.get("name", "")) == package:
            for rng in affected.get("ranges", []):
                for event in rng.get("events", []):
                    if "fixed" in event:
                        return event["fixed"]
    return None

# --- tests/fake_osv.py ---
"""A local stand-in for api.osv.dev serving saved, clearly fake responses."""
import json
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer

VULNS = {
    "OSV-TEST-0001": {
        "id": "OSV-TEST-0001",
        "summary": "Sample advisory used in tests (not a real vulnerability)",
        "affected": [{"package": {"name": "Flask", "ecosystem": "PyPI"},
                      "ranges": [{"type": "ECOSYSTEM",
                                  "events": [{"introduced": "0"}, {"fixed": "2.2.5"}]}]}],
    }
}
VULNERABLE = {("flask", "2.0.1"): ["OSV-TEST-0001"]}


class Handler(BaseHTTPRequestHandler):
    calls: list[str] = []

    def _send(self, body: dict) -> None:
        raw = json.dumps(body).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def do_POST(self) -> None:
        Handler.calls.append(self.path)
        queries = json.loads(self.rfile.read(int(self.headers["Content-Length"])))["queries"]
        results = []
        for q in queries:
            ids = VULNERABLE.get((q["package"]["name"], q["version"]), [])
            results.append({"vulns": [{"id": i, "modified": "2026-01-01T00:00:00Z"} for i in ids]} if ids else {})
        self._send({"results": results})

    def do_GET(self) -> None:
        Handler.calls.append(self.path)
        self._send(VULNS[self.path.rsplit("/", 1)[1]])

    def log_message(self, *args: object) -> None:
        pass


def start() -> tuple[HTTPServer, str]:
    server = HTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server, f"http://127.0.0.1:{server.server_port}"

# --- tests/test_osv.py ---
from pathlib import Path

from repo_auditor.deps import Dependency
from repo_auditor.osv import OSVClient
import fake_osv


def test_reports_vulnerability_with_fixed_version(tmp_path: Path) -> None:
    server, url = fake_osv.start()
    try:
        client = OSVClient(url, cache_path=tmp_path / "osv-cache.json")
        vulns = client.check([Dependency("flask", "2.0.1"), Dependency("rich", "13.7.0")])
        assert [(v.package, v.id, v.fixed) for v in vulns] == [("flask", "OSV-TEST-0001", "2.2.5")]

        # A second run reuses the cached details: only the batch query goes out
        fake_osv.Handler.calls.clear()
        OSVClient(url, cache_path=tmp_path / "osv-cache.json").check([Dependency("flask", "2.0.1")])
        assert fake_osv.Handler.calls == ["/v1/querybatch"]
    finally:
        server.shutdown()
