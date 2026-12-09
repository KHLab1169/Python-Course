import configparser

DEFAULTS = {"host": "127.0.0.1", "port": "8080", "debug": "no", "workers": "4"}


def load_settings(text):
    parser = configparser.ConfigParser()
    parser.read_dict({"server": DEFAULTS})
    parser.read_string(text)
    server = parser["server"]
    return {"host": server.get("host"), "port": server.getint("port"), "debug": server.getboolean("debug"), "workers": server.getint("workers")}
