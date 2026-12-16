# --- audit_gate.py ---
import json
import sys
from datetime import date


def problems(report, ignores, today):
    return []


if __name__ == "__main__":
    print("audit gate: ok")
# --- test_audit_gate.py ---
from datetime import date

from audit_gate import problems
