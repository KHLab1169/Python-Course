# pip install pip-audit, then run: python example-1.py (next to the requirements.txt above)
import json
import subprocess

from packaging.version import Version

run = subprocess.run(["pip-audit", "-r", "requirements.txt", "-f", "json"], capture_output=True, text=True)
report = json.loads(run.stdout)

for package in report["dependencies"]:
    advisories = {}
    for vuln in package.get("vulns", []):
        advisories[vuln["id"]] = vuln
    if not advisories:
        continue
    needed = []
    for vuln in advisories.values():
        fixes = [Version(v) for v in vuln["fix_versions"] if Version(v) > Version(package["version"])]
        needed.append(min(fixes) if fixes else None)
    if None in needed:
        target = "no fix yet for every advisory"
    else:
        target = f"upgrade to {max(needed)}"
    print(f"{package['name']} {package['version']}: {len(advisories)} advisories, {target}")
    for vuln_id, vuln in sorted(advisories.items()):
        print(f"    {vuln_id} ({', '.join(sorted(vuln['aliases']))})")
