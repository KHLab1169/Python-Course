from urllib.parse import urlencode


def api_url(base, path, params):
    """base + / + path, with params as a query string."""
    url = base.rstrip("/") + "/" + path.lstrip("/")
    if params:
        url += "?" + urlencode(params)
    return url


def retry_delays(attempts, first=1.0, limit=30.0):
    """Seconds to wait before each retry: doubling, capped at limit."""
    return [min(first * 2**i, limit) for i in range(attempts)]
