import configparser

DEFAULTS = {"host": "127.0.0.1", "port": "8080", "debug": "no", "workers": "4"}


def load_settings(text):
    """The [server] settings, with defaults filled in and every value checked."""
    parser = configparser.ConfigParser()
    parser.read_dict({"server": DEFAULTS})
    parser.read_string(text)
    server = parser["server"]
    try:
        port = server.getint("port")
    except ValueError:
        raise ValueError("port must be a whole number") from None
    if not 1 <= port <= 65535:
        raise ValueError("port must be from 1 to 65535")
    try:
        workers = server.getint("workers")
    except ValueError:
        raise ValueError("workers must be a whole number") from None
    if workers < 1:
        raise ValueError("workers must be at least 1")
    try:
        debug = server.getboolean("debug")
    except ValueError:
        raise ValueError("debug must be yes or no") from None
    return {"host": server.get("host"), "port": port, "debug": debug, "workers": workers}
