import configparser


def load_settings(text):
    parser = configparser.ConfigParser()
    parser.read_string(text)
    server = parser["server"]
    return {"host": server.get("host"), "port": server.getint("port"), "debug": server.getboolean("debug"), "workers": server.getint("workers")}
