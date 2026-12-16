# --- src/intrusion_watch/report.py ---
from dataclasses import dataclass


@dataclass
class Offender:
    ip: str
    alerts: int = 0


def summarize(alerts, events):
    """Group alerts by IP, most alerts first."""
    return []
# --- src/intrusion_watch/cli.py ---
import argparse

from intrusion_watch.report import summarize
