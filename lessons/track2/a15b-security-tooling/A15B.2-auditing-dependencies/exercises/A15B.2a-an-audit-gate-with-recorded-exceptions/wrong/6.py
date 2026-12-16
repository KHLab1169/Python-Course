# --- audit_gate.py ---
import json
import sys
from datetime import date


def problems(report, ignores, today):
    advisories = {}
    for package in report["dependencies"]:
        for vuln in package.get("vulns", []):
            names = {vuln["id"], *vuln.get("aliases", [])}
            advisories[vuln["id"]] = (package["name"], package["version"], names)

    lines = []
    used = set()
    for ignore in ignores:
        if not ignore.get("reason", "").strip():
            lines.append(f"exception {ignore['id']} has no reason")
        if date.fromisoformat(ignore["expires"]) > today:
            lines.append(f"exception {ignore['id']} expired on {ignore['expires']}: look at it again")

    for vuln_id, (name, version, names) in sorted(advisories.items()):
        covering = [i for i in ignores if i["id"] in names]
        if covering:
            used.update(i["id"] for i in covering)
        else:
            lines.append(f"{name} {version}: {vuln_id} has no fix installed and no exception")

    for ignore in ignores:
        if ignore["id"] not in used:
            lines.append(f"exception {ignore['id']} matches nothing in the report: remove it")
    return lines


def main():
    with open("audit.json") as f:
        report = json.load(f)
    with open("ignores.json") as f:
        ignores = json.load(f)
    lines = problems(report, ignores, date.today())
    for line in lines:
        print(line)
    print("audit gate:", "problems found" if lines else "ok")
    sys.exit(1 if lines else 0)


if __name__ == "__main__":
    main()
# --- test_audit_gate.py ---
from datetime import date

from audit_gate import problems

TODAY = date(2027, 1, 15)


def report(*vulns):
    return {"dependencies": [{"name": "flask", "version": "3.1.0", "vulns": list(vulns)},
                             {"name": "click", "version": "8.1.8", "vulns": []}]}


A = {"id": "PYSEC-1", "aliases": ["GHSA-aaaa", "CVE-2026-1"], "fix_versions": ["3.1.1"]}
B = {"id": "PYSEC-2", "aliases": ["CVE-2026-2"], "fix_versions": []}


def ignore(id_, reason="No fix yet; we don't use the affected feature.", expires="2027-03-31"):
    return {"id": id_, "reason": reason, "expires": expires}


def test_a_clean_report_has_no_problems():
    assert problems(report(), [], TODAY) == []


def test_an_advisory_without_an_exception_is_a_problem():
    assert problems(report(A), [], TODAY) == ["flask 3.1.0: PYSEC-1 has no fix installed and no exception"]


def test_a_repeated_advisory_is_reported_once():
    assert len(problems(report(A, A), [], TODAY)) == 1


def test_an_exception_by_id_covers_it():
    assert problems(report(A), [ignore("PYSEC-1")], TODAY) == []


def test_an_exception_by_alias_covers_it():
    assert problems(report(A), [ignore("GHSA-aaaa")], TODAY) == []


def test_only_the_covered_advisory_is_excused():
    assert problems(report(A, B), [ignore("CVE-2026-2")], TODAY) == [
        "flask 3.1.0: PYSEC-1 has no fix installed and no exception"
    ]


def test_an_expired_exception_is_a_problem():
    assert problems(report(A), [ignore("PYSEC-1", expires="2027-01-14")], TODAY) == [
        "exception PYSEC-1 expired on 2027-01-14: look at it again"
    ]


def test_an_exception_expiring_today_still_holds():
    assert problems(report(A), [ignore("PYSEC-1", expires="2027-01-15")], TODAY) == []


def test_an_exception_needs_a_reason():
    assert problems(report(A), [ignore("PYSEC-1", reason="  ")], TODAY) == ["exception PYSEC-1 has no reason"]


def test_an_unused_exception_is_a_problem():
    assert problems(report(), [ignore("PYSEC-9")], TODAY) == [
        "exception PYSEC-9 matches nothing in the report: remove it"
    ]
