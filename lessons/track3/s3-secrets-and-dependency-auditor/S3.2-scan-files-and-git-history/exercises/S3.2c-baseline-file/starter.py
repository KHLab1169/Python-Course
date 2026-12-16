# --- src/repo_auditor/baseline.py ---
import json


def save_baseline(findings, path):
    path.write_text(json.dumps([f.secret for f in findings]))


def load_baseline(path):
    return json.loads(path.read_text())


def new_findings(findings, accepted):
    return [f for f in findings if f.secret not in accepted]
