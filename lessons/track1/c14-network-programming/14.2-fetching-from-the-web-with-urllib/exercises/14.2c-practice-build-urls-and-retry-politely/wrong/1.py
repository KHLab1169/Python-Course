from urllib.parse import urlencode


def api_url(base, path, params):
    url = base + "/" + path
    if params:
        url += "?" + urlencode(params)
    return url


def retry_delays(attempts, first=1.0, limit=30.0):
    return [min(first * 2**i, limit) for i in range(attempts)]
