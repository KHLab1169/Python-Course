import json


def _number(day, key):
    value = day.get(key) if isinstance(day, dict) else None
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"each day needs a numeric {key}")
    return value


def summarise(text):
    """City, lowest min and highest max from a weather reply."""
    try:
        data = json.loads(text)
    except json.JSONDecodeError as e:
        raise ValueError(f"not JSON: {e}") from None
    if not isinstance(data, dict) or not isinstance(data.get("city"), str):
        raise ValueError("city is missing")
    days = data.get("days")
    if not isinstance(days, list) or not days:
        raise ValueError("days is missing or empty")
    return {
        "city": data["city"],
        "low": min(_number(d, "min") for d in days),
        "high": max(_number(d, "max") for d in days),
    }
