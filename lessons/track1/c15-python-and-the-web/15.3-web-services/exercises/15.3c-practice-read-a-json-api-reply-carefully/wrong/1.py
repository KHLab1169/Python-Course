import json


def summarise(text):
    data = json.loads(text)
    days = data["days"]
    return {"city": data["city"], "low": min(d["min"] for d in days), "high": max(d["max"] for d in days)}
