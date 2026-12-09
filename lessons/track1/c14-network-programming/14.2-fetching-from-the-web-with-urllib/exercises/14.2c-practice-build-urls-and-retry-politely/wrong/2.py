def api_url(base, path, params):
    url = base.rstrip("/") + "/" + path.lstrip("/")
    if params:
        url += "?" + "&".join(f"{k}={v}" for k, v in params.items())
    return url


def retry_delays(attempts, first=1.0, limit=30.0):
    return [min(first * 2**i, limit) for i in range(attempts)]
