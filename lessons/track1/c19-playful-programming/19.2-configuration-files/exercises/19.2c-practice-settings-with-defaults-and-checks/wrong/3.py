import configparser

DEFAULTS = {"host": "127.0.0.1", "port": "8080", "debug": "no", "workers": "4"}


def load_settings(text):
    parser = configparser.ConfigParser()
    parser.read_dict({"server": DEFAULTS})
    parser.read_string(text)
    server = parser["server"]
    port = server.getint("port")
    if not 1 <= port <= 65535:
        raise ValueError("port must be from 1 to 65535")
    return {"host": server.get("host"), "port": port, "debug": server.get("debug") == "yes", "workers": server.getint("workers")}
