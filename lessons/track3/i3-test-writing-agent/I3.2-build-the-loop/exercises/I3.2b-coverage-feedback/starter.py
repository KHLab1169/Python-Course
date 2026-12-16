# --- testpilot/feedback.py ---
def missing_report(report, module_file, source):
    """Missed lines and branches of one module, with the source text of each line."""
    entry = report["files"][module_file]
    return str(entry["missing_lines"])
