# --- triage/__init__.py ---
"""AI bug triage assistant."""
# --- triage/sample.py ---
"""A small, hand-written issue set in GitHub's shape, for offline work and tests."""

# number, created, title, body, component, severity, duplicate_of
ROWS = [
    (1, "2026-01-03", "Login fails with 500 after password reset", "After resetting my password the login page returns a 500 error. Steps: reset password via the email link, then log in with the new password.", "auth", "critical", None),
    (2, "2026-01-05", "Dark mode toggle does not persist", "Switching to dark mode works but after a reload the app is light again.", "ui", "minor", None),
    (3, "2026-01-06", "Sync stops when laptop wakes from sleep", "Files stop syncing after the laptop resumes from sleep until I restart the client.", "sync", "major", None),
    (4, "2026-01-08", "API returns 429 too early", "The rate limit triggers after 20 requests per minute although the docs say 60.", "api", "major", None),
    (5, "2026-01-09", "Cannot log in after changing password, server error 500", "Changed my password from settings, now login shows internal server error 500.", "auth", "critical", 1),
    (6, "2026-01-11", "Settings page button misaligned on mobile", "The save button overlaps the footer on small screens.", "ui", "minor", None),
    (7, "2026-01-12", "Large uploads time out at 2 GB", "Uploading files bigger than 2 GB fails with a timeout in the sync client.", "sync", "major", None),
    (8, "2026-01-14", "Theme resets to light mode on refresh", "The dark theme setting is lost every time the page is refreshed.", "ui", "minor", 2),
    (9, "2026-01-15", "Pagination cursor skips items", "Using the next cursor from /v1/items skips some records when items are added.", "api", "major", None),
    (10, "2026-01-17", "Two-factor code rejected right after setup", "Fresh 2FA setup: the first code from the authenticator app is always rejected.", "auth", "major", None),
    (11, "2026-01-18", "Client stops syncing after resume from sleep mode", "After waking the computer from sleep, sync is stuck until restart.", "sync", "major", 3),
    (12, "2026-01-20", "Typo in onboarding screen", "The welcome screen says recieve instead of receive.", "ui", "minor", None),
    (13, "2026-01-22", "Webhook retries flood endpoint", "Failed webhooks are retried every second with no backoff.", "api", "major", None),
    (14, "2026-01-23", "Rate limiting kicks in at 20 requests instead of 60", "We get HTTP 429 after only 20 calls per minute.", "api", "major", 4),
    (15, "2026-01-25", "Session expires while typing a long post", "The session times out after 15 minutes even while I am active.", "auth", "minor", None),
    (16, "2026-01-27", "Conflict copies created for unchanged files", "Sync creates conflicted copy files even when nothing changed.", "sync", "major", None),
    (17, "2026-01-29", "Uploading 3 GB video fails with timeout", "Big files over 2 GB never finish uploading, the client reports a timeout.", "sync", "major", 7),
    (18, "2026-02-01", "Charts unreadable in dark mode", "Axis labels are black on a dark background in dark mode.", "ui", "minor", None),
    (19, "2026-02-03", "OAuth login loop with Google", "Signing in with Google redirects back to the login page forever.", "auth", "critical", None),
    (20, "2026-02-05", "Items missing when paging through results", "Some records never appear when following the pagination cursor on /v1/items.", "api", "major", 9),
    (21, "2026-02-07", "Data loss when two devices edit same file", "Editing a file on two devices at once loses one set of changes.", "sync", "critical", None),
    (22, "2026-02-09", "Authenticator code fails the first time after enabling 2FA", "Just enabled two-factor auth and the first code is rejected.", "auth", "major", 10),
    (23, "2026-02-11", "Keyboard shortcuts list outdated", "The help page lists shortcuts that no longer exist.", "ui", "minor", None),
    (24, "2026-02-13", "Webhook retries have no backoff", "When my endpoint is down the webhook is retried every second.", "api", "major", 13),
    (25, "2026-02-15", "Google sign-in keeps redirecting to login", "OAuth with Google ends in an endless redirect loop.", "auth", "critical", 19),
    (26, "2026-02-17", "Export to CSV drops unicode characters", "Accented names become question marks in CSV export.", "api", "minor", None),
    (27, "2026-02-19", "Duplicate conflict files after sync", "I keep getting conflicted copy files for files I did not change.", "sync", "major", 16),
    (28, "2026-02-21", "Footer overlaps save button on phone", "On mobile the save button in settings is hidden behind the footer.", "ui", "minor", 6),
    (29, "2026-02-23", "Logged out while writing, session timeout too short", "I lose my session after 15 minutes even though I am typing.", "auth", "minor", 15),
    (30, "2026-02-25", "CSV export breaks accented characters", "Names with accents turn into question marks when exporting CSV.", "api", "minor", 26),
]


def sample_issues() -> list[dict]:
    """Return the sample as GitHub API issue objects."""
    issues = []
    for num, day, title, body, comp, sev, dup in ROWS:
        labels = [{"name": comp}, {"name": f"severity:{sev}"}]
        if dup:
            labels.append({"name": "duplicate"})
            body += f"\n\nDuplicate of #{dup}"
        issues.append({"number": num, "title": title, "body": body, "state": "closed",
                       "created_at": f"{day}T10:00:00Z", "labels": labels})
    return issues
# --- triage/fetch.py ---
"""Download closed issues with labels from a public GitHub repository."""
import argparse
import json
import os
import re
from pathlib import Path

import httpx

from triage.sample import sample_issues

API = "https://api.github.com"
NEXT = re.compile(r'<([^>]+)>;\s*rel="next"')


def make_client(token: str | None = None) -> httpx.Client:
    """An httpx client with GitHub's recommended headers."""
    headers = {"Accept": "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    return httpx.Client(headers=headers, timeout=30)


def fetch_issues(repo: str, client: httpx.Client, max_pages: int = 10, per_page: int = 100) -> list[dict]:
    """Follow rel="next" links and return closed issues, skipping pull requests."""
    url: str | None = f"{API}/repos/{repo}/issues"
    params: dict | None = {"state": "closed", "per_page": per_page}
    issues: list[dict] = []
    for _ in range(max_pages):
        if url is None:
            break
        response = client.get(url, params=params)
        response.raise_for_status()
        issues += [item for item in response.json() if "pull_request" not in item]
        match = NEXT.search(response.headers.get("link", ""))
        url = match.group(1) if match else None
        params = None  # the next URL already carries the query string
    return issues


def keep_fields(issue: dict) -> dict:
    """Keep only what the triage pipeline needs."""
    return {"number": issue["number"], "title": issue["title"], "body": issue.get("body") or "",
            "created_at": issue["created_at"], "labels": [lab["name"] for lab in issue.get("labels", [])]}


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo", nargs="?", default="owner/name", help="for example python/cpython")
    parser.add_argument("--out", default="data/issues.json")
    parser.add_argument("--max-pages", type=int, default=10)
    parser.add_argument("--offline", action="store_true", help="use the built-in sample")
    args = parser.parse_args(argv)
    if args.offline:
        raw = sample_issues()
    else:
        with make_client(os.environ.get("GITHUB_TOKEN")) as client:
            raw = fetch_issues(args.repo, client, args.max_pages)
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps([keep_fields(i) for i in raw], indent=1))
    print(f"saved {len(raw)} issues to {out}")


if __name__ == "__main__":
    main()
# --- tests/test_fetch.py ---
import json

import httpx

from triage.fetch import fetch_issues, keep_fields, main

PAGE2 = "https://api.github.com/repositories/1/issues?state=closed&page=2"


def handler(request: httpx.Request) -> httpx.Response:
    if "page=2" in str(request.url):
        return httpx.Response(200, json=[{"number": 3, "title": "c", "created_at": "x", "labels": []}])
    issues = [
        {"number": 1, "title": "a", "created_at": "x", "labels": [{"name": "ui"}]},
        {"number": 2, "title": "pr", "created_at": "x", "labels": [], "pull_request": {}},
        {"number": 4, "title": "d", "created_at": "x", "labels": []},
    ]
    return httpx.Response(200, json=issues, headers={"link": f'<{PAGE2}>; rel="next"'})


def test_follows_pages_and_skips_pull_requests():
    client = httpx.Client(transport=httpx.MockTransport(handler))
    issues = fetch_issues("o/r", client)
    assert [i["number"] for i in issues] == [1, 4, 3]


def test_page_limit_is_respected():
    client = httpx.Client(transport=httpx.MockTransport(handler))
    assert len(fetch_issues("o/r", client, max_pages=1)) == 2


def test_keep_fields_flattens_labels():
    issue = {"number": 1, "title": "a", "body": None, "created_at": "x", "labels": [{"name": "ui"}]}
    assert keep_fields(issue) == {"number": 1, "title": "a", "body": "", "created_at": "x", "labels": ["ui"]}


def test_offline_mode_writes_sample(tmp_path):
    out = tmp_path / "issues.json"
    main(["--offline", "--out", str(out)])
    data = json.loads(out.read_text())
    assert len(data) == 30 and "duplicate" in data[4]["labels"]
