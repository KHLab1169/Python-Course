from urllib.parse import urlencode


def api_url(base, path, params):
    """base + / + path, with params as a query string."""
    pass


def retry_delays(attempts, first=1.0, limit=30.0):
    """Seconds to wait before each retry: doubling, capped at limit."""
    pass
