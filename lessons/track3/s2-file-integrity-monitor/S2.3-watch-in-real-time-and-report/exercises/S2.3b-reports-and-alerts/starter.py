# --- src/integrity_guard/report.py ---
import json
import urllib.request


def render_report(changes):
    """A Markdown or HTML report with one row per change."""
    return ""


def send_webhook(url, changes):
    """Post a short summary. True on success, False when it fails."""
