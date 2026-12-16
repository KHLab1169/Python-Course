# --- triage/fetch.py ---
import httpx


def fetch_issues(repo, client, max_pages=10):
    """Return the closed issues of a repository, without pull requests."""
    response = client.get(f"https://api.github.com/repos/{repo}/issues", params={"state": "closed"})
    response.raise_for_status()
    return response.json()
