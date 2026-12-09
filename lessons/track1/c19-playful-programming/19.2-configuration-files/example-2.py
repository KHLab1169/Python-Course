import configparser

def load_settings(text):
    config = configparser.ConfigParser()
    config.read_dict({"timer": {"minutes": "4", "volume": "70"}})
    config.read_string(text)
    try:
        minutes = config.getint("timer", "minutes")
        volume = config.getint("timer", "volume")
    except ValueError as error:
        return f"settings error: {error}"
    if not 1 <= minutes <= 15:
        return f"settings error: minutes must be 1 to 15, got {minutes}"
    return {"minutes": minutes, "volume": volume}

print(load_settings("[timer]\nminutes = 5"))
print(load_settings("[timer]\nminutes = five"))
print(load_settings("[timer]\nminutes = 40"))